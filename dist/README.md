# dist/ 构建产物

本目录全部内容由 `scripts/build.py` 生成，**不要手动编辑**。

| 文件 | 说明 |
| --- | --- |
| `rules.txt` | 所有品牌聚合后的合集，按 `meta.json` 的 `order` 排序 |
| `<brand>.txt` | 单品牌规则，可直接单独订阅 |
| `UPSTREAM.md` | 各品牌推荐叠加的上游清单与补充条数 |

订阅地址示例：

```
https://raw.githubusercontent.com/yanli-nyan/more_devices/main/dist/rules.txt
https://raw.githubusercontent.com/yanli-nyan/more_devices/main/dist/xiaomi.txt
```

重新生成：

```bash
python scripts/build.py
```
