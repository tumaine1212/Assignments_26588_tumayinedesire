def count_by_group(data_list, col_name):
    """
    Takes a list of dictionaries and a column name.
    Returns a dictionary showing the count of each unique value in that column.
    """
    counts = {}
    for record in data_list:
        key = record[col_name]
        counts[key] = counts.get(key, 0) + 1
    return counts