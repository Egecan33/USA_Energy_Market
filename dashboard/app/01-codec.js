// Lossless offline data transport. Both paths decode JSON only; source strings stay data.
(function () {
  'use strict';
  const KB = (window.KB = window.KB || {});

  function object(value) {
    return value !== null && typeof value === 'object' && !Array.isArray(value);
  }

  function checksum(bytes) {
    let a = 1;
    let b = 0;
    for (let index = 0; index < bytes.length; index++) {
      a = (a + bytes[index]) % 65521;
      b = (b + a) % 65521;
    }
    return ((b << 16) | a) >>> 0;
  }

  async function inflate(bytes) {
    if (typeof DecompressionStream === 'function') {
      try {
        const stream = new Blob([bytes]).stream().pipeThrough(new DecompressionStream('deflate'));
        return new Uint8Array(await new Response(stream).arrayBuffer());
      } catch (error) {
        // Some browsers expose the constructor without supporting this format or file://.
        // The same checksum check below still rejects damage on the fallback path.
      }
    }
    const inflater = globalThis.fflate || window.fflate;
    if (!inflater || typeof inflater.unzlibSync !== 'function') {
      throw new Error('offline inflater unavailable');
    }
    return inflater.unzlibSync(bytes);
  }

  KB.decodeData = async function decodeData(value) {
    try {
      if (!object(value)) throw new Error('expected an object');
      if (!Object.prototype.hasOwnProperty.call(value, 'encoding')) return value;
      if (value.encoding !== 'deflate-base64' || typeof value.data !== 'string') {
        throw new Error('unsupported encoding');
      }
      if (!value.data || value.data.length % 4 || !/^[A-Za-z0-9+/]*={0,2}$/.test(value.data)) {
        throw new Error('invalid base64');
      }
      const binary = atob(value.data);
      const bytes = Uint8Array.from(binary, character => character.charCodeAt(0));
      if (bytes.length < 6 || (bytes[0] & 15) !== 8 || (bytes[0] >> 4) > 7 ||
          ((bytes[0] << 8) + bytes[1]) % 31 || (bytes[1] & 32)) {
        throw new Error('invalid zlib header');
      }
      const decoded = await inflate(bytes);
      const end = bytes.length;
      const expected = ((bytes[end - 4] << 24) | (bytes[end - 3] << 16) |
                        (bytes[end - 2] << 8) | bytes[end - 1]) >>> 0;
      if (checksum(decoded) !== expected) throw new Error('checksum mismatch');
      const result = JSON.parse(new TextDecoder('utf-8', { fatal: true }).decode(decoded));
      if (!object(result)) throw new Error('expected a decoded object');
      return result;
    } catch (error) {
      throw new Error(`Cannot decode dashboard data: ${error.message || 'invalid transport'}`);
    }
  };
})();
