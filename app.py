
# # from flask import Flask, render_template, request
# # import pandas as pd
# # import oracledb

# # app = Flask(__name__)

# # # Oracle 연결
# # conn = oracledb.connect(
# #     user='hr',
# #     password='1234',
# #     dsn='localhost:1521/XEPDB1'
# # )

# # @app.route('/')
# # def index():

# #     # 병원 종류 리스트
# #     hospital_list = ['정신병원', '요양병원','종합병원','상급종합병원']

# #     # 권역 리스트
# #     region_list = ['전체지역', '수도권', '경상도', '충청도', '전라도', '강원도']

# #     # 사용자가 선택한 병원 종류
# #     selected_hospital = request.args.get('hospital')

# #     if selected_hospital is None:
# #         selected_hospital = '정신병원'

# #     # 병원 종류에 따라 테이블 선택
# #     if selected_hospital == '정신병원':

# #         query = """
# #         SELECT *
# #         FROM MENTAL_HOSPITAL
# #         ORDER BY YEAR
# #         """

# #     elif selected_hospital == '요양병원':

# #         query = """
# #         SELECT *
# #         FROM NURSING_HOSPITAL
# #         ORDER BY YEAR
# #         """

# #     elif selected_hospital == '종합병원':

# #         query = """
# #         SELECT *
# #         FROM COM_HOSPITAL
# #         ORDER BY YEAR
# #         """

# #     elif selected_hospital == '상급종합병원':

# #         query = """
# #         SELECT *
# #         FROM HIGH_HOSPITAL
# #         ORDER BY YEAR
# #         """
# #     # 데이터 읽기
# #     df = pd.read_sql(query, conn)

# #     # 연도 리스트
# #     year_list = ['전체연도'] + df['YEAR'].astype(str).tolist()

# #     # 사용자가 선택한 연도
# #     selected_year = request.args.get('year')

# #     if selected_year is None:
# #         selected_year = '전체연도'

# #     # 사용자가 선택한 권역
# #     selected_region = request.args.get('region')

# #     if selected_region is None:
# #         selected_region = '전체지역'

# #     # 선택한 연도 데이터
# #     if selected_year == '전체연도':

# #         selected_data = {
# #             'SU': df['SU'].sum(),
# #             'GYEONG': df['GYEONG'].sum(),
# #             'CHUNG': df['CHUNG'].sum(),
# #             'JEON': df['JEON'].sum(),
# #             'GANG': df['GANG'].sum()
# #         }

# #     else:

# #         selected_year_int = int(selected_year)

# #         selected_data = df[df['YEAR'] == selected_year_int].iloc[0]

# #     return render_template(

# #         'index.html',

# #         hospital_list=hospital_list,
# #         selected_hospital=selected_hospital,

# #         year_list=year_list,
# #         selected_year=selected_year,

# #         region_list=region_list,
# #         selected_region=selected_region,

# #         years=df['YEAR'].tolist(),

# #         su=df['SU'].tolist(),
# #         gyeong=df['GYEONG'].tolist(),
# #         chung=df['CHUNG'].tolist(),
# #         jeon=df['JEON'].tolist(),
# #         gang=df['GANG'].tolist(),

# #         latest_su=selected_data['SU'],
# #         latest_gyeong=selected_data['GYEONG'],
# #         latest_chung=selected_data['CHUNG'],
# #         latest_jeon=selected_data['JEON'],
# #         latest_gang=selected_data['GANG']
# #     )

# # if __name__ == '__main__':
# #     app.run(debug=True)




# from flask import Flask, render_template, request
# import pandas as pd
# import oracledb

# app = Flask(__name__)

# # Oracle 연결
# conn = oracledb.connect(
#     user='hr',
#     password='1234',
#     dsn='localhost:1521/XEPDB1'
# )

# @app.route('/')
# def index():

#     # 병원 종류 리스트
#     hospital_list = ['정신병원', '요양병원','종합병원','상급종합병원']

#     # 권역 리스트
#     region_list = ['전체지역', '수도권', '경상도', '충청도', '전라도', '강원도']

#     # 사용자가 선택한 병원 종류
#     selected_hospital = request.args.get('hospital')

#     if selected_hospital is None:
#         selected_hospital = '정신병원'

#     # 병원 종류에 따라 테이블 선택
#     if selected_hospital == '정신병원':

#         query = """
#         SELECT *
#         FROM MENTAL_HOSPITAL
#         ORDER BY YEAR
#         """

#     elif selected_hospital == '요양병원':

#         query = """
#         SELECT *
#         FROM NURSING_HOSPITAL
#         ORDER BY YEAR
#         """

#     elif selected_hospital == '종합병원':

#         query = """
#         SELECT *
#         FROM COM_HOSPITAL
#         ORDER BY YEAR
#         """

#     elif selected_hospital == '상급종합병원':

#         query = """
#         SELECT *
#         FROM HIGH_HOSPITAL
#         ORDER BY YEAR
#         """
#     # 데이터 읽기
#     df = pd.read_sql(query, conn)

#     # 연도 리스트
#     year_list = ['전체연도'] + df['YEAR'].astype(str).tolist()

#     # 사용자가 선택한 연도
#     selected_year = request.args.get('year')

#     if selected_year is None:
#         selected_year = '전체연도'

#     # 사용자가 선택한 권역
#     selected_region = request.args.get('region')

#     if selected_region is None:
#         selected_region = '전체지역'
        
#     if selected_year == '전체연도':
#         selected_data = {
#             'SU': df['SU'].sum(),
#             'GYEONG': df['GYEONG'].sum(),
#             'CHUNG': df['CHUNG'].sum(),
#             'JEON': df['JEON'].sum(),
#             'GANG': df['GANG'].sum()
#         }
#     else:
#         selected_data = df[df['YEAR'] == int(selected_year)].iloc[0]

#     # 선택한 연도 데이터
#     chart_labels = []
#     chart_data = []
#     datasets = []
    

#     df_filtered = df.copy()

# # 권역 컬럼 매핑
#     region_col_map = {
#         '수도권': 'SU',
#         '경상도': 'GYEONG',
#         '충청도': 'CHUNG',
#         '전라도': 'JEON',
#         '강원도': 'GANG'
#     }

   
#     # ===== 전체연도 (line 그래프) =====
#     if selected_year == '전체연도':

#         chart_labels = df['YEAR'].tolist()

#         if selected_region == '전체지역':
#             datasets = [
#                 {'label': '수도권', 'data': df['SU'].tolist(), 'borderColor': 'blue'},
#                 {'label': '경상도', 'data': df['GYEONG'].tolist(), 'borderColor': 'red'},
#                 {'label': '충청도', 'data': df['CHUNG'].tolist(), 'borderColor': 'green'},
#                 {'label': '전라도', 'data': df['JEON'].tolist(), 'borderColor': 'orange'},
#                 {'label': '강원도', 'data': df['GANG'].tolist(), 'borderColor': 'purple'},
#             ]
#         else:
#             col = region_col_map[selected_region]

#             datasets = [{
#                 'label': selected_region,
#                 'data': df[col].tolist(),
#                 'borderColor': 'blue'
#             }]

#     # ===== 특정 연도 (bar 그래프) =====
#     else:

#         year = int(selected_year)
#         row = df[df['YEAR'] == year].iloc[0]
#         selected_data = row

#         if selected_region == '전체지역':

#             chart_labels = ['수도권', '경상도', '충청도', '전라도', '강원도']

#             chart_data = [
#                 row['SU'],
#                 row['GYEONG'],
#                 row['CHUNG'],
#                 row['JEON'],
#                 row['GANG']
#             ]

#         else:
#             col = region_col_map[selected_region]

#             chart_labels = [selected_region]
#             chart_data = [row[col]]
    


#     return render_template(

#         'index.html',

#         chart_labels=chart_labels,

#         chart_data=chart_data,
#         datasets=datasets,

#         hospital_list=hospital_list,
#         selected_hospital=selected_hospital,

#         year_list=year_list,
#         selected_year=selected_year,

#         region_list=region_list,
#         selected_region=selected_region,

#         years=df['YEAR'].tolist(),

#         su=df['SU'].tolist(),
#         gyeong=df['GYEONG'].tolist(),
#         chung=df['CHUNG'].tolist(),
#         jeon=df['JEON'].tolist(),
#         gang=df['GANG'].tolist(),

#         latest_su=selected_data['SU'],
#         latest_gyeong=selected_data['GYEONG'],
#         latest_chung=selected_data['CHUNG'],
#         latest_jeon=selected_data['JEON'],
#         latest_gang=selected_data['GANG']
#     )

# if __name__ == '__main__':
#     app.run(debug=True)

from flask import Flask, render_template, request
import pandas as pd
import oracledb

app = Flask(__name__)

conn = oracledb.connect(
    user='hr',
    password='1234',
    dsn='localhost:1521/XEPDB1'
)

@app.route('/')
def index():

    hospital_list = ['정신병원', '요양병원', '종합병원', '상급종합병원']
    region_list = ['전체지역', '수도권', '경상도', '충청도', '전라도', '강원도']

    selected_hospital = request.args.get('hospital') or '정신병원'
    selected_year = request.args.get('year') or '전체연도'
    selected_region = request.args.get('region') or '전체지역'

    # 테이블 선택
    table_map = {
        '정신병원': 'MENTAL_HOSPITAL',
        '요양병원': 'NURSING_HOSPITAL',
        '종합병원': 'COM_HOSPITAL',
        '상급종합병원': 'HIGH_HOSPITAL'
    }

    query = f"SELECT * FROM {table_map[selected_hospital]} ORDER BY YEAR"
    df = pd.read_sql(query, conn)

    df['YEAR'] = df['YEAR'].astype(int)

    year_list = ['전체연도'] + df['YEAR'].astype(str).tolist()

    # -----------------------------
    # selected_data (카드용)
    # -----------------------------
    if selected_year == '전체연도':
        selected_data = {
            'SU': int(df['SU'].sum()),
            'GYEONG': int(df['GYEONG'].sum()),
            'CHUNG': int(df['CHUNG'].sum()),
            'JEON': int(df['JEON'].sum()),
            'GANG': int(df['GANG'].sum())
        }
    else:
        selected_year_int = int(selected_year)

        filtered = df[df['YEAR'] == selected_year_int]

        if filtered.empty:
            selected_data = {
                'SU': 0,
                'GYEONG': 0,
                'CHUNG': 0,
                'JEON': 0,
                'GANG': 0
            }
        else:
            selected_data = filtered.iloc[0]

    # -----------------------------
    # Chart 기본
    # -----------------------------
    chart_labels = []
    datasets = []

    region_col_map = {
        '수도권': 'SU',
        '경상도': 'GYEONG',
        '충청도': 'CHUNG',
        '전라도': 'JEON',
        '강원도': 'GANG'
    }
    region_data = [
    ('수도권', 'SU', '#e06666'),
    ('강원도', 'GANG', '#f6b26b'),
    ('충청도', 'CHUNG', '#895594'),
    ('전라도', 'JEON', '#93c47d'),
    ('경상도', 'GYEONG', '#6672e0')
    ]

    # =========================
    # 1. 전체연도 → LINE
    # =========================
    if selected_year == '전체연도':

        chart_labels = df['YEAR'].tolist()

        if selected_region == '전체지역':

        #     datasets = [
        #     {'label': '수도권', 'data': df['SU'].astype(int).tolist()},
        #     {'label': '경상도', 'data': df['GYEONG'].astype(int).tolist()},
        #     {'label': '충청도', 'data': df['CHUNG'].astype(int).tolist()},
        #     {'label': '전라도', 'data': df['JEON'].astype(int).tolist()},
        #     {'label': '강원도', 'data': df['GANG'].astype(int).tolist()},
        # ]
            datasets = []

            for name, col, color in region_data:

                datasets.append({
                    'label': name,
                    'data': df[col].astype(int).tolist(),
                    'borderColor': color,
                    'backgroundColor': color,
                    'fill': False,
                    'tension': 0.3
                })

        else:
            col = region_col_map[selected_region]

            datasets = [{
                'label': selected_region,
                'data': df[col].tolist()
            }]

        chart_type = 'line'

    # =========================
    # 2. 특정연도 → BAR
    # =========================
    # else:

    #     year = int(selected_year)
    #     filtered = df[df['YEAR'] == year]
    #     if filtered.empty:
    #         row = {
    #             'SU': 0,
    #             'GYEONG':0,
    #             'CHUNG': 0,
    #             'JEON':0,
    #             'GANG':0
    #         }
    #     else:
    #         row = filtered.iloc[0].to_dict()
    #         # 추가
    #         row = {k: int(v) for k, v in row.items()}
        

    #     if selected_region == '전체지역':

    #     #     chart_labels = ['수도권', '경상도', '충청도', '전라도', '강원도']
    #     #     chart_data = [
    #     #     int(row['SU']),
    #     #     int(row['GYEONG']),
    #     #     int(row['CHUNG']),
    #     #     int(row['JEON']),
    #     #     int(row['GANG'])
    #     # ]
    #         chart_labels = []
    #         chart_data = []
    #         background_colors = []

    #         for name, col, color in region_data:

    #             chart_labels.append(name)
    #             chart_data.append(int(row[col]))
    #             background_colors.append(color)

    #     else:
    #         col = region_col_map[selected_region]
    #         chart_labels = [selected_region]
    #         chart_data = [row[col]]

    #     # datasets = [{
    #     #     'label': selected_hospital,
    #     #     'data': chart_data,
    #     #     'backgroundColor': background_colors
    #     # }]
    #     datasets = []

    #     for name, col, color in region_data:

    #         datasets.append({
    #             'label': name,
    #             'data': [int(row[col])],
    #             'backgroundColor': color
    #         })

    #     chart_labels = [selected_hospital]

    #     chart_type = 'bar'
    else:

        year = int(selected_year)

        filtered = df[df['YEAR'] == year]

        if filtered.empty:

            row = {
                'SU': 0,
                'GYEONG': 0,
                'CHUNG': 0,
                'JEON': 0,
                'GANG': 0
            }

        else:

            row = filtered.iloc[0].to_dict()
            row = {k: int(v) for k, v in row.items()}

        # -----------------------------
        # 전체지역 선택
        # -----------------------------
        if selected_region == '전체지역':

            chart_labels = ['수도권', '강원도', '충청도', '전라도', '경상도']

            chart_data = [
                row['SU'],
                row['GANG'],
                row['CHUNG'],
                row['JEON'],
                row['GYEONG']
            ]

            background_colors = [
                '#e06666',
                '#f6b26b',
                '#895594',
                '#93c47d',
                '#6672e0'
            ]

            datasets = [{
                'label': selected_hospital,
                'data': chart_data,
                'backgroundColor': background_colors,
                'borderRadius': 10
            }]

        # -----------------------------
        # 특정 권역 선택
        # -----------------------------
        else:

            col = region_col_map[selected_region]

            color_map = {
                '수도권': '#e06666',
                '강원도': '#f6b26b',
                '충청도': '#895594',
                '전라도': '#93c47d',
                '경상도': '#6672e0'
            }

            chart_labels = [selected_region]

            datasets = [{
                'label': selected_region,
                'data': [row[col]],
                'backgroundColor': color_map[selected_region],
                'borderRadius': 10
            }]

        chart_type = 'bar'

    return render_template(
        'index.html',

        chart_labels=chart_labels,
        datasets=datasets,
        chart_type=chart_type,

        hospital_list=hospital_list,
        selected_hospital=selected_hospital,

        year_list=year_list,
        selected_year=selected_year,

        region_list=region_list,
        selected_region=selected_region,

        latest_su=selected_data['SU'],
        latest_gyeong=selected_data['GYEONG'],
        latest_chung=selected_data['CHUNG'],
        latest_jeon=selected_data['JEON'],
        latest_gang=selected_data['GANG']
    )

if __name__ == '__main__':
    app.run(debug=True)