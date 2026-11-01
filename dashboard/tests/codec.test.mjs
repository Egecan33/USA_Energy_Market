import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { deflateSync } from 'node:zlib';
import vm from 'node:vm';

function codec(native = false) {
  const context = { window: {}, Uint8Array, TextDecoder, atob, Blob, Response };
  if (native) context.DecompressionStream = DecompressionStream;
  vm.createContext(context);
  for (const file of [...(native ? [] : ['../vendor/fflate/fflate-0.8.2.min.js']), '../app/01-codec.js']) {
    vm.runInContext(readFileSync(new URL(file, import.meta.url), 'utf8'), context);
  }
  return { KB: context.window.KB, context };
}
function pack(data) {
  return { encoding: 'deflate-base64', data: deflateSync(JSON.stringify(data)).toString('base64') };
}
const hostile = { title: '</script><script>globalThis.executed=true</script>', unicode: 'şğıİ 🌐', rows: Array.from({length:1000}, (_,i)=>({id:i,value:i*1.5})) };
for (const native of [false, true]) {
  test(`decodes legacy objects and lossless packed data (${native ? 'native' : 'offline fallback'})`, async () => {
    const { KB, context } = codec(native);
    assert.equal(await KB.decodeData(hostile), hostile);
    assert.deepEqual(JSON.parse(JSON.stringify(await KB.decodeData(pack(hostile)))), hostile);
    assert.equal(context.executed, undefined);
  });
  test(`rejects corrupt and unsupported transport (${native ? 'native' : 'offline fallback'})`, async () => {
    const { KB } = codec(native);
    for (const data of [null, [], {encoding:'other',data:'eA=='}, {encoding:'deflate-base64',data:'!'}, {encoding:'deflate-base64',data:'eA=='}, pack([]), pack(null)]) {
      await assert.rejects(KB.decodeData(data), /dashboard data/i);
    }
    const bytes = deflateSync(JSON.stringify(hostile));
    bytes[bytes.length - 1] ^= 1; // Adler checksum must be checked even by the vendored inflater.
    await assert.rejects(KB.decodeData({encoding:'deflate-base64',data:bytes.toString('base64')}), /dashboard data/i);
  });
}
test('uses offline decoder when a browser exposes an unsupported native decompressor', async () => {
  const context = { window: {}, Uint8Array, TextDecoder, atob, Blob, Response, DecompressionStream: class { constructor() { throw new Error('unsupported'); } } };
  vm.createContext(context);
  for (const file of ['../vendor/fflate/fflate-0.8.2.min.js', '../app/01-codec.js']) vm.runInContext(readFileSync(new URL(file, import.meta.url), 'utf8'), context);
  assert.deepEqual(JSON.parse(JSON.stringify(await context.window.KB.decodeData(pack(hostile)))), hostile);
});
