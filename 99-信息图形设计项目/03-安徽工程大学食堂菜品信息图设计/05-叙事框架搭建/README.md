# 05｜叙事框架搭建
## 主叙事：《今天吃什么？》
1. **食堂在哪里？** canteen_name + latitude + longitude → 校园地图（坐标必须现场/可靠地图核验）。
2. **有哪些菜可以选？** canteen_id + category + dish_id → 类别数量堆叠条形图。
3. **一顿饭花多少钱？** dish_id + price_cny + canteen_id → 价格分布点图、箱线图或排序条。
4. **10元、15元、20元能吃什么？** dish_id + price_cny + meal combination → 预算餐盘图鉴；若是组合餐需要明示组合规则与总价。
5. **学生在意什么？** question_id + answer_value → 问卷比例图，附答卷数与样本限制。

先保证各模块数据真实可得，再选择突出哪组结论；没有现成结果时只写问题，不预设“最便宜食堂”或“最好吃菜品”。


## 本轮完善入口
- [新增详细规范](三层阅读与数据门槛.md)
