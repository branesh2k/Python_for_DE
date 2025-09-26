

def read_data(data):
    with open(data, 'r') as file:
        for line in file:
            yield line.strip()


for line in read_data('trip_data.csv'):
    print(line)
