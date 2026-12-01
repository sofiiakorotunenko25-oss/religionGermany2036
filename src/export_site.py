from pathlib import Path
import json, pandas as pd
ROOT=Path(__file__).resolve().parents[1]
names={'history':'germany_model_intervals','rates':'germany_model_rates','backcast':'germany_backcast','backcast_cohorts':'germany_backcast_cohorts','cohort_forecast':'germany_2036_cohort_ranges','national':'germany_2036_national_ranges','population':'germany_2036_population_shares','sensitivity':'germany_2036_sensitivity','weights':'germany_weight_sensitivity','proxy':'germany_proxy_cohorts','stability':'germany_cohort_stability'}
def export(source=ROOT/'results'):
 payload={k:json.loads(pd.read_csv(Path(source)/(v+'.csv')).to_json(orient='records')) for k,v in names.items()}
 (ROOT/'docs/data.js').write_text('window.RESEARCH_DATA = '+json.dumps(payload,ensure_ascii=False,separators=(',',':'))+';\n')
if __name__=='__main__':export()
