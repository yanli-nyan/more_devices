# scripts/

| 脚本 | 说明 |
| --- | --- |
| `build.py` | 扫描 `rules/<brand>/`，校验结构并生成 `dist/` 产物 |

## 用法

```bash
python scripts/build.py           # 校验 + 生成 dist/
python scripts/build.py --check   # 只校验
python scripts/build.py --strict  # 有警告也失败（CI 使用）
```

## 校验内容

- 每个品牌目录必须包含 `rules.txt` 与 `meta.json`；
- `meta.json` 必须有 `id`/`name`/`title`，且 `id` 与目录名一致；
- 注释必须用 `!`，不能用 `#`；
- 重复规则会去重并给出警告；
- `meta.json` 的 `upstream` 引用了 `sources/upstream.json` 中不存在的 id 会报错；
- `sources/upstream.json` 的条目缺少 `license` 会报错；
- 缺少 `basis` 会给出提示（建议说明与上游的关系）。

> `--strict` 下警告即失败，用于 CI。
