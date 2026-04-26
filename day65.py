import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from pathlib import Path

def load_dataset(file_path):
    return pd.read_csv(file_path)


BASE_DIR = Path(__file__).resolve().parent

def calculate_similarity(matrix):
    similarity = cosine_similarity(matrix)
    return pd.DataFrame(similarity, index=matrix.index, columns=matrix.index)

def recommend_movies(user_id, ratings_matrix, user_similarity):
    similar_users = user_similarity[user_id].sort_values(ascending=False).index[1:]  # Get top similar users, excluding the user itself
    recommended_movies = {}
    
    for similar_user in similar_users:
        watched_movies = ratings_matrix.loc[similar_user][ratings_matrix.loc[similar_user] > 0]
        for movie, rating in watched_movies.items():
            if ratings_matrix.loc[user_id, movie] == 0:  # Only recommend movies not yet rated by the user
                if movie not in recommended_movies:
                    recommended_movies[movie] = rating
                else:
                    recommended_movies[movie] += rating
    return sorted(recommended_movies.items(), key=lambda x: x[1], reverse=True)  # Return movies sorted by aggregated rating

def main():
    print("Welcome to the Movie Recommendation System!")
    ratings = load_dataset(BASE_DIR / 'movie_rating.csv')
    ratings_matrix = ratings.pivot_table(index="user", columns="movie", values="rating").fillna(0)
    user_similarity = calculate_similarity(ratings_matrix)
    
    user_id = int(input("Enter your user ID (1-25): "))
    if user_id not in ratings_matrix.index:
        print(f"User {user_id} not found in the dataset.")
        return

    recommendations = recommend_movies(user_id, ratings_matrix, user_similarity)
    print(f"Recommended movies for user {user_id}:")
    for movie, score in recommendations:
        print(f"{movie}: {score:.2f}")

if __name__ == "__main__":
    main()
     
#ratings = load_dataset('movie_rating.csv')
#print(ratings.head())
#ratings_matrix = ratings.pivot_table(index="user", columns="movie", values="rating").fillna(0)
#print(ratings_matrix)
#user_similarity = calculate_similarity(ratings_matrix)
#print(user_similarity)
#recommendations = recommend_movies(1, ratings_matrix, user_similarity)
#print("Recommended movies for user 1:")
#for movie, score in recommendations[:5]:  # Print top 5 recommendations
#    print(f"{movie}: {score:.2f}")

