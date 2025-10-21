
def calculate_moving_average(data, window):

    if len(data) < window:
        return []

    #list to store the moving averages
    averages = []


    for i in range(len(data) - window + 1):
        current_window = data[i : i + window]  
        window_average = sum(current_window) / window  
        averages.append(window_average)  


    return averages
