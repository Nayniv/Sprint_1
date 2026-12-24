string_input = '1h 45m,360s,25m,30m 120s,2h 60s'
total_minutes = 0
times_list = string_input.split(',')

for times in times_list:
    time = times.split()
    for t in time:
        if 'h' in t:
            hours = int(t.replace('h',''))
            total_minutes +=  hours * 60
        if 'm' in t:
            minutes = int(t.replace('m', ''))
            total_minutes += minutes
        if 's' in t:
            secondes = int(t.replace('s', ''))
            total_minutes += secondes // 60

print(total_minutes)

