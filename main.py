import json

# Allocate memory as temp db before being saved to file.
_movie_db = {}

#Addinv move to DB Function
def add_movie():
    title = input('Enter the movie title: ')
    genre = input("Enter movie genre: ")
    director = input('Enter name of director: ')
    release_date = input('Enter movie release date (yyyy-mm-dd): ')
    actors = input('Enter the names of the actors (separated by a comma): ')
    # Turns string into a list of actors
    actors = actors.split(', ') 
    
    movie_db[title] = {
        "genre": genre,
        "director": director,
        "release_date": release_date,
        "actors": actors
    }

    
    print(f'{title} has been added to Database!')

# Edit a movie function
def edit_movie():
    #get movie to edit from user
    current_movie = input('Enter the movie to edit: ')
   
    # If movie entered exists as key
    if current_movie in movie_db:
        print(f'Current information for {current_movie}')
        #Dump serialized JSON data (string formatted json object)
        print(json.dumps(movie_db[current_movie], indent=4))

        genre = input("Enter movie genre (or press Enter to keep current value): ")
        director = input('Enter name of director (or press Enter to keep current value): ') 
        release_date = input('Enter movie release date release date (yyyy-mm-dd) (or press Enter to keep current value): ')
        actors = input('Enter the names of the actors (separated by a comma) (or press Enter to keep current value): ')
        # Turns string into a list of actors
        actors = actors.split(', ')

        # Update db with new information 
        if genre:
            movie_db[current_movie]['genre'] = genre
        if director:
            movie_db[current_movie]['director'] = director
        if release_date:
            movie_db[current_movie]['release_date'] = release_date
        if actors:
            movie_db['current_movie']['actors']

        print(f' {current_movie} has been updated!')
   
    else:
        print(f' {current_movie} is not in Database. Try Again.')


# Main function for main program logic
def main():
    while True:
        print('\n===== Movie Database Management System ==== \n')
        print('1. Add a movie')
        print('2. Edit a movie')
        print('3. Delet a movie')
        print('4. View all movies')
        print('5. Search movies')
        print('6. Save data to file')
        print('7. Load a movie from file')
        print('8. Exit \n')
                    
        choice = input('Enter your choice: ')

        if choice == '1':
            print('Add movie')
        elif choice == '2':
            print('choice 2')
        elif choice == '3':
            print('choice 3')
        elif choice == '4':
            print('choice 4')
        elif choice == '5':
            print('choice 5')
        elif choice == '6':
            print('choice 6')
        elif choice == '7':
            print('choice 7')
        elif choice == '8':
            print('Goodbye')
            break   
        else:
            print('Invalid Choice. Please Try Again')

    


if __name__ == "__main__":


# Delete a movie
def delete_movie():
    current_movie = input('Enter movie title to delete: ')

    if current_movie in movie_db:
        del movie_db[current_movie]
        print(f' {current_movie}')
























    if __name__ == "__main__":
        main()
