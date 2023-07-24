def extract_csv_line(line):
    fields = []
    field = ""
    inside_quotes = False

    for char in line:
        if char == ',' and not inside_quotes:
            fields.append(field)
            field = ""
        elif char == '"':
            inside_quotes = not inside_quotes
        else:
            field += char

    fields.append(field.strip())
    return fields


def calculate_average_revenue_per_film(data):
    average_revenue_by_actor = {}

    for actor_data in data:
        actor = actor_data[0]
        total_revenue = float(actor_data[1])
        num_films = int(actor_data[2])
        average_revenue = total_revenue / num_films

        if '"' in actor:
            actor = actor.replace('"', '')

        if actor in average_revenue_by_actor:
            average_revenue_by_actor[actor].append(average_revenue)
        else:
            average_revenue_by_actor[actor] = [average_revenue]

    return average_revenue_by_actor


def find_actor_with_highest_average_revenue(average_revenue_by_actor):
    highest_average_actor = None
    highest_average_revenue = 0.0

    for actor, average_revenue_list in average_revenue_by_actor.items():
        avg_revenue = sum(average_revenue_list) / len(average_revenue_list)

        if avg_revenue > highest_average_revenue:
            highest_average_revenue = avg_revenue
            highest_average_actor = actor

    return highest_average_actor, highest_average_revenue


def main():
    actors_data = []
    with open("actors.csv", "r") as file:
        lines = file.readlines()
        for line in lines[1:]:
            fields = extract_csv_line(line)
            actors_data.append(fields)

    average_revenue_by_actor = calculate_average_revenue_per_film(actors_data)

    highest_average_actor, highest_average_revenue = find_actor_with_highest_average_revenue(
        average_revenue_by_actor)

    result = f"Ator/atrizes com a maior media de faturamento por filme:\n{highest_average_actor}: {highest_average_revenue:.2f}"

    with open("etapa-3.txt", "w") as output_file:
        output_file.write(result)


if __name__ == "__main__":
    main()
