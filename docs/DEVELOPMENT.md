# Pengembangan

```bash
pip install -e ".[dev]"
pytest
```
Verifikasi tambahan bila `kotlinc` tersedia:
```bash
kotlinc tests/fixtures/shop/src -d before.jar
source-navigator tests/fixtures/shop --output /tmp/shop_annotated
kotlinc /tmp/shop_annotated/src -d after.jar
```
