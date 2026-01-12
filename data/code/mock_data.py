#########################################
# 1. 跨城交通
#########################################

cross_city_train_departure = [
    {
        "origin_id": "wh_001",
        "destination_id": "cd_001",
        "train_number": "D366",
        "duration": "640",
        "cost": "420.0",
        "origin_station": "武汉站",
        "destination_station": "成都东站"
    },
    # 噪声车次
    {
        "origin_id": "wh_002",
        "destination_id": "cd_002",
        "train_number": "G1274",
        "duration": "610",
        "cost": "660.0",
        "origin_station": "武汉站",
        "destination_station": "成都东站"
    }
]

cross_city_train_back = [
    {
        "origin_id": "cd_003",
        "destination_id": "wh_003",
        "train_number": "G350",
        "duration": "600",
        "cost": "650.0",
        "origin_station": "成都东站",
        "destination_station": "武汉站"
    },
    # 噪声：时间长价格高
    {
        "origin_id": "cd_004",
        "destination_id": "wh_004",
        "train_number": "Z672",
        "duration": "980",
        "cost": "320.0",
        "origin_station": "成都站",
        "destination_station": "武昌站"
    }
]

cross_city_train_transfer = []


#########################################
# 2. 景点（成都）—— attractions = [[...]]
#########################################

attractions = [
    [
        # 必选景点
        {"id":"a_cd_001","name":"大慈寺","cost":20.0,"type":"宗教文化","rating":4.7,"duration":150.0},
        {"id":"a_cd_002","name":"百花潭公园","cost":0.0,"type":"城市公园","rating":4.6,"duration":180.0},
        {"id":"a_cd_003","name":"成都动物园","cost":25.0,"type":"动物园","rating":4.5,"duration":200.0},

        # 其他可用高质量景点
        {"id":"a_cd_004","name":"人民公园","cost":0.0,"type":"公园","rating":4.7,"duration":150.0},
        {"id":"a_cd_005","name":"武侯祠","cost":50.0,"type":"历史","rating":4.6,"duration":210.0},
        {"id":"a_cd_006","name":"宽窄巷子","cost":0.0,"type":"历史街区","rating":4.5,"duration":160.0},

        # 噪声：低评分、奇怪类型
        {"id":"a_cd_007","name":"偏远工业区旧址","cost":30.0,"type":"工业遗迹","rating":3.1,"duration":60.0},
        {"id":"a_cd_008","name":"废弃教学楼参观点","cost":10.0,"type":"奇怪景点","rating":2.9,"duration":40.0}
    ]
]


#########################################
# 3. 酒店（成都）—— accommodations = [[...]]
#########################################

accommodations = [
    [
        # 满足 ≥三星级
        {"id":"h_cd_001","name":"成都锦江之星品尚酒店","cost":320.0,"type":"三星级","rating":4.5,"feature":"交通便利"},
        {"id":"h_cd_002","name":"成都雅斯特国际酒店","cost":390.0,"type":"三星级","rating":4.6,"feature":"房间宽敞"},
        {"id":"h_cd_003","name":"成都假日智选酒店","cost":460.0,"type":"四星级","rating":4.7,"feature":"设施齐全"},
        {"id":"h_cd_004","name":"成都明宇豪雅酒店","cost":580.0,"type":"四星级","rating":4.8,"feature":"高品质服务"},

        # 噪声（不可入住）
        {"id":"h_cd_005","name":"背街小旅馆A","cost":90.0,"type":"招待所","rating":3.0,"feature":"简陋"},
        {"id":"h_cd_006","name":"城乡结合部民宿C","cost":120.0,"type":"民宿","rating":3.2,"feature":"距离景区远"}
    ]
]


#########################################
# 4. 餐饮（成都）—— restaurants = [[...]]
#########################################

restaurants = [
    [
        # 必选：鸡肉类
        {"id":"r_cd_001","name":"成都鸡肉小馆","cost":48.0,"type":"川菜","rating":4.7,"recommended_food":"鸡肉","queue_time":10.0,"duration":70.0},
        {"id":"r_cd_002","name":"武侯鸡肉饭堂","cost":52.0,"type":"快餐","rating":4.5,"recommended_food":"鸡肉","queue_time":12.0,"duration":60.0},

        # 必选：榴莲酥
        {"id":"r_cd_003","name":"锦里榴莲酥点心铺","cost":35.0,"type":"甜品","rating":4.6,"recommended_food":"榴莲酥","queue_time":15.0,"duration":50.0},
        {"id":"r_cd_004","name":"宽窄巷子榴莲味道屋","cost":38.0,"type":"甜品","rating":4.4,"recommended_food":"榴莲酥","queue_time":15.0,"duration":55.0},

        # 优质本地餐饮
        {"id":"r_cd_005","name":"老成都川味馆","cost":58.0,"type":"川菜","rating":4.7,"recommended_food":"宫保鸡丁","queue_time":20.0,"duration":90.0},
        {"id":"r_cd_006","name":"小龙坎简餐","cost":62.0,"type":"川菜","rating":4.5,"recommended_food":"火锅套餐","queue_time":18.0,"duration":110.0},

        # 噪声（不符需求）
        {"id":"r_cd_007","name":"高端牛排西餐厅Z","cost":480.0,"type":"西餐","rating":3.8,"recommended_food":"牛排","queue_time":30.0,"duration":120.0},
        {"id":"r_cd_008","name":"不卫生小吃摊G","cost":15.0,"type":"小吃","rating":2.9,"recommended_food":"烤串","queue_time":8.0,"duration":25.0}
    ]
]
