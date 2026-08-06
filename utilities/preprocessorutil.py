def find_col(df,coltype="all"):
    if(coltype=='all'):
        return df.columns
    if(coltype=='numerical'):
        columns = [col for col in df.columns if df[col].dtype!='O']
        return columns
    if(coltype=='categorical'):
        columns = [col for col in df.columns if df[col].dtype=='O']
        return columns
    if(coltype=="null"):
        all_col = find_col(df,coltype="all")
        null_col = all_col[df.isnull().any()].tolist()
        return null_col




