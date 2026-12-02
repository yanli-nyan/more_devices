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
- `maintainers` 为空会给出警告。

> `--strict` 下警告即失败，所以新增品牌时请填写 `maintainers`，并在 `vivo/rules.txt` 的正则规则场景下确认警告是否符合预期。
