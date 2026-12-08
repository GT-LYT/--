# 04｜基础数据集构建
**一行一记录、一列一字段、一格一值**；原始数值不混写单位、描述或多个名称。

## 建议五表
1. 食堂表：canteen_id、canteen_name、campus、location_text、latitude、longitude、observed_at、source_id
2. 档口表：stall_id、canteen_id、stall_name、stall_category、source_id
3. 菜品表：dish_id、stall_id、dish_name、category、protein_type、image_id
4. 价格供应观察表：observation_id、dish_id、observed_date、observed_time、meal_period、price_cny、available、source_id、verification
5. 问卷长表：response_id、question_id、answer_value、survey_date（不采姓名学号手机号）。

## 字段类型与规则
- 名义：食堂、档口、菜品、品类、荤素、餐次、来源编号
- 定量：价格（元）、经纬度、评分（若评分量表定义清楚）
- 时间：日期/时间
- 图像：图片 ID 或路径；单独记录版权/拍摄许可
- 缺失值应留空/NA，**不能把没有观察到写成 0**。
- 同一道菜不同日期或餐次的价格分别做观察记录。

## 文件
[价格供应观察空白CSV](价格供应观察_空白模板.csv) 为字段模板，**不包含真实采样记录**。


## 本轮完善入口
- [新增详细规范](字段字典与统计规则.md)
