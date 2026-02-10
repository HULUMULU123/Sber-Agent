import asyncio
from preprocess.run_pipeline import run_pipeline


print(asyncio.run(run_pipeline("./data/final_risk_data.xlsx")))
