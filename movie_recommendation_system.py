import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer
movies=pd.read_csv("movies.csv")
ratings=pd.read_csv("ratings.csv")
movies["genres"]=movies["genres"].fillna("")
tfidf=TfidfVectorizer(stop_words="english")
matrix=tfidf.fit_transform(movies["genres"])
similarity=cosine_similarity(matrix)
def recommend(movie_name):
  movie_name=movie_name.lower().strip()
  for i, title in enumerate(movies["title"]):
    title_without_year = title.split(" (")[0].lower().strip()

    if title_without_year == movie_name:
        index = i
        break
     
  else:
    return []
  scores=list(enumerate(similarity[index]))
  scores=sorted(scores,key=lambda x: x[1],reverse=True)
  recommendations=[]
  for i in scores[1:6]:
    recommendations.append(movies.iloc[i[0]]["title"])
  return recommendations