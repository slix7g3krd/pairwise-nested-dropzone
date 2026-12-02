# pairwise-nested-dropzone

## 领域

应用开发

## 主题

嵌套拖放区域高亮

## 说明

高亮按最内层、计数按全局平衡、放置按目标归属。

## 目录

- `web/__init__.py`
- `web/dropzone.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_dropzone.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
