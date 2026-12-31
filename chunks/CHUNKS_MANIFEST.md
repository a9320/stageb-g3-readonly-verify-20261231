# CHUNKS_MANIFEST · givegpt.rar · base64 分块（8 块）

**目标文件**：`givegpt.rar`，47131 字节，SHA-256 `2069221b23f96a4d0e90b5a491276899df3536a3983d1fe6ccf45d5e9c32ba8b`。
**拼法**：按 part01 → part08 顺序，把每个 `chunks/partNN.txt` 的全部文本原样（无换行、无空白）依次拼接，
得到 62844 个字符的 base64 串；`base64.b64decode(...)` 后应为 47131 字节且 sha256 一致。
每块长度是 4 的倍数，可单独解码。

| 块 | 字符数 | 文本 sha256 | 解码字节数 | 解码后 sha256 |
|---|---|---|---|---|
| `part01.txt` | 8000 | `793415763a159d8f345dfb1a60a5fa06bb6372eedb2ec44c610d80dd707ecccb` | 6000 | `ac6c98c84f9466e4c013862c7156061a1cf87c3babc3e80301ee762b2d2b00fe` |
| `part02.txt` | 8000 | `d5ae4a0aed989d6867b32ff84201757c1bf1c0a23e7dc5b3bb0c3b275c599859` | 6000 | `15555d31ec609b8193796a1127dbc161ba124fc809935d2e87eeed45e91da480` |
| `part03.txt` | 8000 | `e1f75226a8aeae8b64f381141f4f1ccf8080804b7ef8689cd16749a7d65d3298` | 6000 | `a24d38920a7b6dbb8b44c366318a7d0d6aaf2d60aa8445f7c4eb386d1931d726` |
| `part04.txt` | 8000 | `80cae033aa9e1de066333ca3006c5d3c80dfe2240f25c02aaadcb855906f41dc` | 6000 | `dd3ab6c603d01ee1f656ebd039feb27e5ba8d54a773cf99eba738ecdbb8a8e71` |
| `part05.txt` | 8000 | `176342fe1b0cd6bf9e568166b399ceb341bfa1bcfad336b8c9fdafbaf811be38` | 6000 | `5ee1f70b5721647d196b9a26923148c4882de6efba9c0fc933cb4f10c8fca597` |
| `part06.txt` | 8000 | `b4e7c56e5667eb8fbe60550f72671c627034137d2c17be9c0ab1b152f616c140` | 6000 | `3003246560ee573b87071cb30e957eee5a4cf6b85645a714dea3925c110b2e52` |
| `part07.txt` | 8000 | `0a0f4a4f2ebe5a113cf4a7631fc61f6cd348f2fef0d0961e1ed94f9fd946c04f` | 6000 | `048106e57e887d205677058634af2f7c38d21ac4aef779ff733c11cb57caf5fb` |
| `part08.txt` | 6844 | `93b3cfee650986355f66d7903eb87389ab0a8ab52a40d507aec1c795195e3afe` | 5131 | `f7c37c7f4d5218d3a2f0484f0294cd183bf48b64daf7f821f52fac71ad277930` |

## 机器可读清单（JSON；顺序即拼接顺序）

```json
[{"part": "part01.txt", "chars": 8000, "text_sha256": "793415763a159d8f345dfb1a60a5fa06bb6372eedb2ec44c610d80dd707ecccb", "decoded_bytes": 6000, "decoded_sha256": "ac6c98c84f9466e4c013862c7156061a1cf87c3babc3e80301ee762b2d2b00fe"}, {"part": "part02.txt", "chars": 8000, "text_sha256": "d5ae4a0aed989d6867b32ff84201757c1bf1c0a23e7dc5b3bb0c3b275c599859", "decoded_bytes": 6000, "decoded_sha256": "15555d31ec609b8193796a1127dbc161ba124fc809935d2e87eeed45e91da480"}, {"part": "part03.txt", "chars": 8000, "text_sha256": "e1f75226a8aeae8b64f381141f4f1ccf8080804b7ef8689cd16749a7d65d3298", "decoded_bytes": 6000, "decoded_sha256": "a24d38920a7b6dbb8b44c366318a7d0d6aaf2d60aa8445f7c4eb386d1931d726"}, {"part": "part04.txt", "chars": 8000, "text_sha256": "80cae033aa9e1de066333ca3006c5d3c80dfe2240f25c02aaadcb855906f41dc", "decoded_bytes": 6000, "decoded_sha256": "dd3ab6c603d01ee1f656ebd039feb27e5ba8d54a773cf99eba738ecdbb8a8e71"}, {"part": "part05.txt", "chars": 8000, "text_sha256": "176342fe1b0cd6bf9e568166b399ceb341bfa1bcfad336b8c9fdafbaf811be38", "decoded_bytes": 6000, "decoded_sha256": "5ee1f70b5721647d196b9a26923148c4882de6efba9c0fc933cb4f10c8fca597"}, {"part": "part06.txt", "chars": 8000, "text_sha256": "b4e7c56e5667eb8fbe60550f72671c627034137d2c17be9c0ab1b152f616c140", "decoded_bytes": 6000, "decoded_sha256": "3003246560ee573b87071cb30e957eee5a4cf6b85645a714dea3925c110b2e52"}, {"part": "part07.txt", "chars": 8000, "text_sha256": "0a0f4a4f2ebe5a113cf4a7631fc61f6cd348f2fef0d0961e1ed94f9fd946c04f", "decoded_bytes": 6000, "decoded_sha256": "048106e57e887d205677058634af2f7c38d21ac4aef779ff733c11cb57caf5fb"}, {"part": "part08.txt", "chars": 6844, "text_sha256": "93b3cfee650986355f66d7903eb87389ab0a8ab52a40d507aec1c795195e3afe", "decoded_bytes": 5131, "decoded_sha256": "f7c37c7f4d5218d3a2f0484f0294cd183bf48b64daf7f821f52fac71ad277930"}]
```

