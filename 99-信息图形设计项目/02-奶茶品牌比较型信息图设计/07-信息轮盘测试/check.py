"""核对海报转录表，运行 python3 check.py。"""
import csv
from hashlib import sha256
from pathlib import Path

root = Path(__file__).resolve().parents[1]
data = root / "04-基础数据集构建"


def read(name):
    with (data / (name + ".csv")).open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


d = read("饮品明细")
s = read("系列构成")
assert [x["饮品名称"] for x in d] == ['奇韵观音', '苹果茉莉绿', '锦鲤红茶', '六窨茉莉绿茶', '四季春茶', '冰淇淋红茶', '红茶玛奇朵', '葡萄柚绿', '可可芭蕾', '四季奶青', '奶茶', '六窨茉莉奶绿', '抹茶奶茶', '薄荷奶绿', '藏青盐咸奶绿', '阿华田', 'A2牛乳红茶', '草莓A2牛乳绿茶', '苹果奶绿', 'QQ美莓奶茶', '蔓越莓奶绿', '奶绿装芒', '小珍珠奶茶', '四季春珍波椰', '布丁奶茶', '波霸奶茶', '椰果奶茶', '金桔柠檬', '柠檬汁', '香柠养乐多']
assert [x["编号"] for x in d if x["圆心示例"] == "是"] == ["26"]
for i, x in enumerate(d):
    assert x["编号"] == f"{i+1:02}"
    assert int(x["起始角度"]) == i * 12
    assert int(x["终止角度"]) == (i + 1) * 12
assert [int(x["款数"]) for x in s] == [8, 8, 2, 4, 5, 3]
assert [int(x["右栏顺序"]) for x in s] == [1, 2, 6, 4, 3, 5]
for x in s:
    ids = [int(y["编号"]) for y in d if y["系列"] == x["系列"]]
    assert ids == list(range(int(x["首号"]), int(x["末号"]) + 1))
    assert len(ids) == int(x["款数"])
    assert 12 * len(ids) == int(x["角度"])
    assert round(len(ids) * 100 / 30, 1) == float(x["占比百分数"])
assert [int(x["门店数"]) for x in read("门店省份")] == [596, 504, 424]
assert [float(x["占比百分数"]) for x in read("选址构成")] == [40.2, 35.6, 20.6, 3.6]
ages = read("年龄对照")
assert [float(x["用户占比百分数"]) for x in ages] == [14, 31, 24, 16, 14]
assert [float(x["消费金额占比百分数"]) for x in ages] == [9.8, 31.7, 26.4, 18.4, 13.7]
assert [x["数值"] for x in read("核心指标")] == ["30","6","53.3","1524","49.4","25–30"]
assert sha256((root / "08-设计实施/poster.webp").read_bytes()).hexdigest() == 'ff0bc9d0426a5923c67899fe82c092da1a97634d4595dc820aa21798d0cc2f1d'
print("通过：30 款、6 系列、360°、门店、年龄、核心指标及原图。")
