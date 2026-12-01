from array import array


class RecommendationEngine: #calc movie match % based on tag

    def __init__(self, catalog):
        self.catalog = list(catalog)
        self.match_scores = array("f")

    def _parse_genres(self, genre_text): #splits comma seperated genre string into clean set of tags
        if not genre_text:
            return set()
        return {tag.strip().lower() for tag in genre_text.split(",") if tag.strip()}

    def build_tag_scores(self, user_profile): #builds dict counting how often each genre appears in favorites
        tag_scores = {}
        for movie in user_profile.favorite_movies.all():
            for tag in self._parse_genres(movie.genres):
                tag_scores[tag] = tag_scores.get(tag, 0) + 1
        return tag_scores

    def get_movie_metadata(self, movie): #return movie facts in turple
        return (movie.release_year, movie.runtime)

    def get_top_recommendations(self, user_profile, limit=5): #return sorted list of (match_percentage, movie) tuples
        tag_scores = self.build_tag_scores(user_profile)
        total_weight = sum(tag_scores.values())

        if total_weight == 0:
            return []

        liked_ids = {m.id for m in user_profile.favorite_movies.all()}
        self.match_scores = array("f")
        scored_movies = []

        for movie in self.catalog:
            if movie.id in liked_ids:
                continue

            movie_tags = self._parse_genres(movie.genres)
            raw_points = sum(tag_scores.get(tag, 0) for tag in movie_tags)

            if raw_points > 0:
                percentage = round((raw_points / total_weight) * 100, 1)
                self.match_scores.append(percentage)
                scored_movies.append((percentage, movie))

        scored_movies.sort(key=lambda item: item[0], reverse=True)
        return scored_movies[:limit]