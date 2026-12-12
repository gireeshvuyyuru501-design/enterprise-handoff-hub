from collections import Counter


def run(data):
    tickets = {}
    trace = []
    for key, customer, approved in data['requests']:
        tier = data['customers'].get(customer)
        if key in tickets:
            state = 'Duplicate' if tickets[key]['customer'] == customer else 'Conflict'
        elif not tier:
            state = 'Unknown customer'
        elif approved is not True:
            state = 'Pending'
        else:
            tickets[key] = dict(customer=customer, queue=tier)
            state = 'Created'
        trace.append((key, state))
    return dict(summary=f'{len(tickets)} tickets created', metrics=Counter(s for _,s in trace),
                details=dict(tickets=tickets, audit=trace))
