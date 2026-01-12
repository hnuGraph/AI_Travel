python few_shot.py \
    --questoin_path 'dataset/question.json' \
    --save_path 'commit/code' \
    --predict_path 'commit/predict.json' \
    --model_name 'deepseek-reasoner' \
    --api_key 'sk-6a7aa9618a7648d9a8e5c526dbdbec17' \
    --base_url 'https://api.deepseek.com' \
    --max_concurrency 50 \
    --total_limit 50