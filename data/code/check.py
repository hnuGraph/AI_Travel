from IR_multi_stage import *
import json
from dataclasses import asdict
def ir_from_json(json_str: str) -> IR:
    """从JSON字符串生成IR实例"""
    # 1. 解析JSON为字典
    data: Dict[str, Any] = json.loads(json_str)
    
    # 2. 处理约束条件（将字典转为Expr对象）
    def parse_constraint(constraint_data: Optional[Dict[str, Any]]) -> Optional[Expr]:
        if constraint_data is None:
            return None
        return Expr.from_dict(constraint_data)
    
    def parse_stage(stage_data: Dict[str, Any]) -> stage:
        return stage(
            origin_city=stage_data["original_city"],
            destinate_city=stage_data["destinate_city"],
            travel_days=stage_data["travel_days"],
            attraction_constraints=parse_constraint(stage_data.get("attraction_constraints")),
            accommodation_constraints=parse_constraint(stage_data.get("accommodation_constraints")),
            restaurant_constraints=parse_constraint(stage_data.get("restaurant_constraints")),
        )
    
    # 3. 构建并返回IR实例
    return IR(
        start_date=data["start_date"],
        peoples=data.get("peoples", 1) or 1,
        total_travel_days=data["total_travel_days"],
        budgets=data.get("budgets", 0) or 0,  # 支持默认值
        children_num=data.get("children_num", 0) or 0,
        stages=[parse_stage(stage_data) for stage_data in data["stages"]],
        departure_transport_constraints=parse_constraint(data.get("departure_transport_constraints")),
        back_transport_constraints=parse_constraint(data.get("back_transport_constraints")),
        intermediate_transport_constraints=parse_constraint(data.get("intermediate_transport_constraints")),
    )

def dynamic_constraint_from_json(json_str: str) -> dynamic_constraint:
    """从JSON字符串生成dynamic_constraint实例"""
    # 1. 解析JSON为字典
    data: Dict[str, Any] = json.loads(json_str)
    
    # 2. 工具函数：将字典转为Expr对象（处理None情况）
    def parse_expr(expr_data: Optional[Dict[str, Any]]) -> Optional[Expr]:
        if expr_data is None:
            return None
        return Expr.from_dict(expr_data)
    
    # 3. 映射所有字段（基础字段直接取，Expr字段通过parse_expr转换）
    num_travlers=data.get("num_travlers",1) or 1
    return dynamic_constraint(
        # 基础字段
        num_travlers=data.get("num_travlers",1) or 1,
        children_num=data.get("children_num", 0) or 0,
        rooms_per_night=data.get("rooms_per_night", num_travlers // 2) or num_travlers // 2,
        peoples_per_car = data.get("peoples_per_car",4) or 4,
        multi_stage=data.get("multi_stage",False) or False,
        # 时间相关
        daily_total_time=parse_expr(data.get("daily_total_time")),
        daily_queue_time=parse_expr(data.get("daily_queue_time")),
        daily_total_restaurant_time=parse_expr(data.get("daily_total_restaurant_time")),
        daily_transportation_time=parse_expr(data.get("daily_transportation_time")),
        total_active_time=parse_expr(data.get("total_active_time")),
        total_queue_time=parse_expr(data.get("total_queue_time")),
        total_restaurant_time=parse_expr(data.get("total_restaurant_time")),  # 保持原始拼写
        total_transportation_time=parse_expr(data.get("total_transportation_time")),

        
        # 交通相关
        infra_city_transportation=data.get("infra_city_transportation", None),  # 使用默认值
        
        # 预算相关
        total_budget=parse_expr(data.get("total_budget")),
        total_meal_budget=parse_expr(data.get("total_meal_budget")),
        total_attraction_ticket_budget=parse_expr(data.get("total_attraction_ticket_budget")),
        total_hotel_budget=parse_expr(data.get("total_hotel_budget")),
        total_transportation_budget=parse_expr(data.get("total_transportation_budget")),
        daily_total_budget=parse_expr(data.get("daily_total_budget")),
        daily_total_meal_budget=parse_expr(data.get("daily_total_meal_budget")),
        daily_total_attraction_ticket_budget=parse_expr(data.get("daily_total_attraction_ticket_budget")),
        daily_total_hotel_budget=parse_expr(data.get("daily_total_hotel_budget")),
        daily_total_transportation_budget=parse_expr(data.get("daily_total_transportation_budget")),
        
        # 额外信息
        extra=data.get("extra") or ""
    )
def ir_to_json(ir: IR) -> str:
    """将IR实例序列化为JSON字符串"""
    # 先将IR转为字典，约束字段通过to_dict()序列化
    ir_dict = asdict(ir)
    # 处理约束字段的序列化
    return json.dumps(ir_dict, ensure_ascii=False, indent=2)
def dynamic_constraint_to_dict(dc: "dynamic_constraint") -> Dict[str, Any]:
    """将 dynamic_constraint 实例转为字典（替代 dataclasses.asdict()）"""
    # 明确列出 dynamic_constraint 的所有字段（需与类定义完全一致）
    fields = [
        # 基础字段
        "num_travlers", "rooms_per_night","children_num","multi_stage", "peoples_per_car",
        # 时间相关
        "daily_total_time", "daily_queue_time", "daily_total_meal_time", "daily_transportation_time",
        "total_active_time", "total_queue_time", "total_restaurant_time", "total_transportation_time",
        # 交通相关
        "infra_city_transportation",
        # 预算相关
        "total_budget", "total_meal_budget", "total_attraction_ticket_budget", "total_hotel_budget",
        "total_transportation_budget", "daily_total_budget", "daily_total_meal_budget",
        "daily_total_attraction_ticket_budget", "daily_total_hotel_budget", "daily_total_transportation_budget",
        # 额外信息
        "extra"
    ]
    
    result = {}
    for field in fields:
        # 获取字段值
        value = getattr(dc, field, None)
        # 如果是 Expr 类型，调用 to_dict() 序列化
        if isinstance(value, Expr):
            result[field] = value.to_dict()
        else:
            result[field] = value

    return json.dumps(result, ensure_ascii=False, indent=2)


gpt_5_file = "D:\\资料\\AI攻略生成比赛\\基于多智能体协同的高价值信息生成-数据集相关文件\\基于多智能体协同的高价值信息生成-数据集相关文件\\Ai_travel\\reference.json"
deepseek_file = "D:\\资料\\AI攻略生成比赛\\基于多智能体协同的高价值信息生成-数据集相关文件\\基于多智能体协同的高价值信息生成-数据集相关文件\\Ai_travel\\new_reference.json"

json_gpt = {}
json_deepseek = {}

with open(gpt_5_file, 'r', encoding='utf-8') as f:
    json_gpt = json.load(f)
with open(deepseek_file, 'r', encoding='utf-8') as f:
    json_deepseek = json.load(f)

for key in json_gpt:
    gpt = json_gpt[key]
    deepseek = json_deepseek[key]
    ir_gpt = ir_from_json(gpt['static'])
    ir_deepseek = ir_from_json(deepseek['static'])
    ir_gpt.budgets = ir_deepseek.budgets = 0
    ir_gpt.children_num = ir_deepseek.children_num = 0
    ir_gpt.peoples = ir_deepseek.peoples = 1
    ir_gpt.start_date = ir_deepseek.start_date = "1"
    dc_gpt = dynamic_constraint_from_json(gpt['dynamic'])
    dc_deepseek = dynamic_constraint_from_json(deepseek['dynamic'])
    dc_gpt.multi_stage = dc_deepseek.multi_stage = False
    dc_gpt.num_travlers = dc_deepseek.num_travlers = 1
    dc_gpt.children_num = dc_deepseek.children_num = 0
    dc_gpt.rooms_per_night = dc_deepseek.rooms_per_night = 1
    dc_gpt.peoples_per_car = dc_deepseek.peoples_per_car = 4
    dc_gpt.extra = dc_deepseek.extra = ""
    dc_gpt.daily_total_time = dc_deepseek.daily_total_time = None
    str_static_gpt = ir_to_json(ir_gpt)
    str_static_deepseek = ir_to_json(ir_deepseek)
    str_dynamic_gpt = dynamic_constraint_to_dict(dc_gpt)
    str_dynamic_deepseek = dynamic_constraint_to_dict(dc_deepseek)
    if str_static_gpt != str_static_deepseek:
        print(f"问题{key} static 不一致")
    if str_dynamic_gpt != str_dynamic_deepseek:
        print(f"问题{key} dynamic 不一致")

