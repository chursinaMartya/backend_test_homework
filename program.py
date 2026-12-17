from datetime import datetime, date, timedelta
from decimal import Decimal

DATE_FORMAT = '%Y-%m-%d'

goods = {
    'Яйца': [{'amount': Decimal('1'), 'expiration_date': date(2023, 6, 24)}],
    'Яйца гусиные': [{'amount': Decimal('4'), 'expiration_date': date(2023, 7, 15)}],
    'Морковь': [{'amount': Decimal('2'), 'expiration_date': date(2023, 8, 6)}]
}

def add(items, title, amount, expiration_date=None):
    if title not in items:
        items[title] = []
    expiration_date = datetime.strptime(
        expiration_date,
        DATE_FORMAT
        ).date() if expiration_date else expiration_date
    list.append(
        items[title],
        {'amount': amount, 'expiration_date': expiration_date}
    )
    

def add_by_note(items, note):
    parts = str.split(note, ' ')
    if len(str.split(parts[-1], '-')) == 3:
        expiration_date = parts[-1]
        good_amount = Decimal(parts[-2])
        title = str.join(' ', parts[0:-2])

        add(items, title, good_amount, expiration_date)

    else:
        good_amount = Decimal(parts[-1])
        title = str.join(' ', parts[0:-1])

        add(items, title, good_amount)


def find(items, needle):
    amounts = []
    for item in items.keys():
        if needle.lower() in item.lower():
            list.append(amounts, item)
    
    return amounts


def get_amount(items, needle):
    product_amount = Decimal('0')
    titles = find(items, needle)
    for title in titles:
        for item in items[title]:
            product_amount += Decimal(item['amount'])

    return product_amount


def get_expired(items, in_advance_days=0):
    result = []
    today = date.today()
    for title, parts in items.items():
        amount = Decimal('0')
        for part in parts:
            if (part['expiration_date'] is not None 
            and (part['expiration_date'] == today 
            or part['expiration_date'] <= today + timedelta(days=in_advance_days))
            ):
                amount += Decimal(part['amount'])
        
        if amount > 0:
            list.append(result, (title, amount))

    return result
