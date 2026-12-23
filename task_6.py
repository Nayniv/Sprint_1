types = {
    1: 'Блокирующий',
    2: 'Критический',
    3: 'Значительный',
    4: 'Незначительный',
    5: 'Тривиальный'
}

tickets = {
    1: ['API_45', 'API_76', 'E2E_4'],
    2: ['UI_19', 'API_65', 'API_76', 'E2E_45'],
    3: ['E2E_45', 'API_45', 'E2E_2'],
    4: ['E2E_9', 'API_76'],
    5: ['E2E_2', 'API_61']
}


def remove_duplicates(tickets_dict):
    seen_tickets = set()
    cleaned_tickets = {}

    for level in sorted(tickets_dict.keys()):
        unique_list = []
        for ticket in tickets_dict[level]:
            if ticket not in seen_tickets:
                unique_list.append(ticket)
                seen_tickets.add(ticket)
        cleaned_tickets[level] = unique_list

    return cleaned_tickets


def group_tickets_by_type(types_dict, tickets_dict):
    cleaned_tickets = remove_duplicates(tickets_dict)
    tickets_by_type = {}

    for level, bug_type in types_dict.items():
        tickets_by_type[bug_type] = cleaned_tickets.get(level, [])

    return tickets_by_type


tickets_by_type = group_tickets_by_type(types, tickets)
print(tickets_by_type)
