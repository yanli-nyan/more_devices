# templates/

新品牌模板。新增品牌时：

```bash
cp -r templates/brand rules/<brand-id>
```

然后修改 `meta.json`（`id` 必须与目录名一致）、`rules.txt`（追加规则）和 `README.md`（说明副作用）。

字段说明：

| 字段 | 必填 | 说明 |
| --- | --- | --- |
| `id` | 是 | 与目录名一致的小写英文标识 |
| `name` | 是 | 英文名，用于文件与标识 |
| `title` | 是 | 合集中的显示标题 |
| `description` | 是 | 一句话覆盖范围 |
| `basis` | 是 | 与上游的关系：基于哪个上游、补充了什么 |
| `upstream` | 否 | 推荐叠加的上游 id，引用 `sources/upstream.json` |
| `order` | 否 | 合集排序，默认 100，通用类建议 90 |
| `os` | 否 | 涉及的系统版本 |
| `tags` | 否 | 检索标签 |
| `maintainers` | 否 | GitHub 用户名列表，需要时再填 |
