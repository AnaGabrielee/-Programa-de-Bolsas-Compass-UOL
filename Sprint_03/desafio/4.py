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


def find_most_frequent_movies(actors_data):
    movie_frequency = {}

    for actor_data in actors_data:
        movies = actor_data[4].split(",")
        for movie in movies:
            movie_frequency[movie] = movie_frequency.get(movie, 0) + 1

    max_frequency = max(movie_frequency.values())
    most_frequent_movies = [
        movie for movie, freq in movie_frequency.items() if freq == max_frequency]

    return most_frequent_movies, max_frequency


actors_data = []
with open("actors.csv", "r") as file:
    lines = file.readlines()
    for line in lines[1:]:
        fields = parse_csv_line(line)
        actors_data.append(fields)

most_frequent_movies, max_frequency = find_most_frequent_movies(actors_data)

with open('etapa-4.txt', 'w') as arquivo_saida:
    arquivo_saida.write("Filmes mais frequentes:\n")
    for movie in most_frequent_movies:
        arquivo_saida.write(f"- {movie}, Frequencia: {max_frequency}\n")
