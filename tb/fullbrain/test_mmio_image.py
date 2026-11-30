"""Check word placement across the DMA image loader's chunk boundary."""

import ctypes
import mmap
import struct

from boards.kv260.runtime.fullbrain_mmio import write_image


def test_aligned_image_write_keeps_offsets_across_chunks(tmp_path):
    first = 0xDEADBEEF12345678
    last = 0x76543210FEDCBA98
    chunk_words = (1024 * 1024) // 8
    image = tmp_path / "edges.bin"
    image.write_bytes(struct.pack("<Q", first) * chunk_words + struct.pack("<Q", last))
    start = 7
    capacity = start + chunk_words + 2

    with mmap.mmap(-1, capacity * 8) as buffer:
        words = (ctypes.c_uint64 * capacity).from_buffer(buffer)
        try:
            write_image(words, start, image)
            assert words[start - 1] == 0
            assert words[start:start + chunk_words] == [first] * chunk_words
            assert words[start + chunk_words] == last
            assert words[start + chunk_words + 1] == 0
        finally:
            del words
