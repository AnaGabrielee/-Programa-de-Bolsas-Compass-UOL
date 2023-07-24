def parse_csv_line(line):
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


def calculate_total_gross_by_actor(actors_data):
    total_gross_by_actor = {}

    for actor_data in actors_data:
        actor_name = actor_data[0]
        gross_revenue = float(actor_data[1].replace(',', ''))

        if '"' in actor_name:
            actor_name = actor_name.replace('"', '')

        total_gross_by_actor[actor_name] = total_gross_by_actor.get(
            actor_name, 0) + gross_revenue

    return total_gross_by_actor


def sort_actors_by_gross(total_gross_by_actor):
    sorted_actors = sorted(total_gross_by_actor.items(),
                           key=lambda x: x[1], reverse=True)
    return sorted_actors


def main():
    actors_data = []
    with open("actors.csv", "r") as file:
        lines = file.readlines()
        for line in lines[1:]:
            fields = parse_csv_line(line)
            actors_data.append(fields)

    total_gross_by_actor = calculate_total_gross_by_actor(actors_data)

    sorted_actors = sort_actors_by_gross(total_gross_by_actor)

    with open('etapa-5.txt', 'w') as arquivo_saida:
        arquivo_saida.write(
            "Lista ordenada pelo faturamento bruto dos atores em ordem decrescente:\n")
        for actor, total_gross in sorted_actors:
            arquivo_saida.write(f"{actor}: {total_gross:.2f}\n")


if __name__ == "__main__":
    main()
