'''This script calculates top-n success rates for the whole protein dataset.'''

import pandas as pd

cols = ['pocket', 'top', 'percentage']
#df = pd.read_csv('topn_across_all_dvo_lig.csv', names=cols)
df = pd.read_csv('topn_across_all_dcc.csv', names=cols)

count_1 = 0
count_2 = 0
count_3 = 0
count_4 = 0
count_5 = 0
count_6 = 0
count_7 = 0


for i in range(0, len(df), 7):
    top_1_found = False
    top_2_found = False
    top_3_found = False
    top_4_found = False
    top_5_found = False
    top_6_found = False
    chunk = df.iloc[i:i+7]
    for index, row in chunk.iterrows():
        if row['top'] == 'top_1' and row['percentage'] == 100:
            count_1 += 1
            top_1_found = True
        elif row['top'] == 'top_2' and (row['percentage'] == 100 and not top_1_found):
            count_2 += 1
            top_2_found = True
        elif row['top'] == 'top_3' and (row['percentage'] == 100 and not (top_2_found or top_1_found)):
            count_3 += 1
            top_3_found = True
        elif row['top'] == 'top_4' and (row['percentage'] == 100 and not (top_2_found or top_1_found or top_3_found)):
            count_4 += 1
            top_4_found = True
        elif row['top'] == 'top_5' and (row['percentage'] == 100 and not (top_2_found or top_1_found or top_3_found or top_4_found)):
            count_5 += 1
            top_5_found = True
        elif row['top'] == 'top_6' and (row['percentage'] == 100 and not (top_2_found or top_1_found or top_3_found or top_4_found or top_5_found)):
            count_6 += 1
            top_6_found = True
        elif row['top'] == 'top_7' and (row['percentage'] == 100 and not (top_2_found or top_1_found or top_3_found or top_4_found or top_5_found or top_6_found)):
            count_7 += 1

succes_rate_top_one = round(count_1 / 59 * 100, 2)
succes_rate_top_two = round(count_2 / 59 * 100, 2) + succes_rate_top_one
succes_rate_top_three = round(count_3 / 59 * 100, 2) + succes_rate_top_two
succes_rate_top_four = round(count_4 / 59 * 100, 2) + succes_rate_top_three
succes_rate_top_five = round(count_5 / 59 * 100, 2) + succes_rate_top_four
succes_rate_top_six = round(count_6 / 59 * 100, 2) + succes_rate_top_five
succes_rate_top_seven = round(count_7 / 59 * 100, 2) + succes_rate_top_six

data = {'top-1': [succes_rate_top_one], 'top-3': [succes_rate_top_three], 'top-5': [succes_rate_top_five], 'top-7': [succes_rate_top_seven]}
df_new = pd.DataFrame(data)
#df_new.to_csv('success_rate_dvo_lig_all.csv')
df_new.to_csv('success_rate_dcc_all.csv')
