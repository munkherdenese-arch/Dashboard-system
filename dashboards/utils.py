import pandas as pd

def process_excel_to_json(file_obj):
    try:
        df = pd.read_excel(file_obj)
        
        # Огноог текст болгох
        for col in df.select_dtypes(include=['datetime']):
            df[col] = df[col].dt.strftime('%Y-%m-%d')
            
        # Мөнгөн дүнг (таслалтай) тоо руу хөрвүүлэх (жишээ нь: "2,500,000" -> 2500000)
        for col in df.columns:
            if df[col].dtype == 'object':
                try:
                    df[col] = df[col].str.replace(',', '').astype(float)
                except:
                    pass

        df = df.where(pd.notnull(df), None)
        return df.to_dict(orient='records')
    except Exception as e:
        print(f"Error: {e}")
        return None