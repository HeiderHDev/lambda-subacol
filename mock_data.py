import json

POPULAR_MOVIES = {
    "page": 1,
    "results": [
        {
            "id": 1,
            "title": "Inception",
            "overview": "A thief who steals corporate secrets through the use of dream-sharing technology.",
            "release_date": "2010-07-16",
            "poster_path": "/9gk7adHYeDvHkCSEqAvQNLV5Uge.jpg",
            "backdrop_path": "/s3TBrRGB1iav7gFOCNx3H31MoES.jpg",
            "vote_average": 8.8,
            "vote_count": 32000,
            "adult": False,
            "genre_ids": [28, 878, 53],
            "original_language": "en",
            "original_title": "Inception",
            "popularity": 100.0,
            "video": False
        },
        {
            "id": 2,
            "title": "The Dark Knight",
            "overview": "When the menace known as the Joker wreaks havoc and chaos on the people of Gotham.",
            "release_date": "2008-07-18",
            "poster_path": "/qJ2tW6WMUDux911r6m7haRef0WH.jpg",
            "backdrop_path": "/hqkIcbrOHL86UncnHIsHVcVmzue.jpg",
            "vote_average": 9.0,
            "vote_count": 28000,
            "adult": False,
            "genre_ids": [28, 80, 18],
            "original_language": "en",
            "original_title": "The Dark Knight",
            "popularity": 95.0,
            "video": False
        },
        {
            "id": 3,
            "title": "Interstellar",
            "overview": "A team of explorers travel through a wormhole in space in an attempt to ensure humanity's survival.",
            "release_date": "2014-11-07",
            "poster_path": "/gEU2QniE6E77NI6lCU6MxlNBvIx.jpg",
            "backdrop_path": "/rAiYTfKGqDCRIIqo664sY9XZIvQ.jpg",
            "vote_average": 8.6,
            "vote_count": 25000,
            "adult": False,
            "genre_ids": [12, 18, 878],
            "original_language": "en",
            "original_title": "Interstellar",
            "popularity": 90.0,
            "video": False
        },
        {
            "id": 4,
            "title": "Pulp Fiction",
            "overview": "The lives of two mob hitmen, a boxer, a gangster and his wife intertwine in four tales of violence and redemption.",
            "release_date": "1994-10-14",
            "poster_path": "/d5iIlFn5s0ImszYzBPb8JPIfbXD.jpg",
            "backdrop_path": "/suaEOtk1N1sgg2MTM7oZd2cfVp3.jpg",
            "vote_average": 8.9,
            "vote_count": 22000,
            "adult": False,
            "genre_ids": [53, 80],
            "original_language": "en",
            "original_title": "Pulp Fiction",
            "popularity": 85.0,
            "video": False
        },
        {
            "id": 5,
            "title": "The Shawshank Redemption",
            "overview": "Two imprisoned men bond over a number of years, finding solace and eventual redemption through acts of common decency.",
            "release_date": "1994-09-23",
            "poster_path": "/q6y0Go1tsGEsmtFryDOJo3dEmqu.jpg",
            "backdrop_path": "/kXfqcdQKsToO0OUXHcrrNCHDBzO.jpg",
            "vote_average": 9.3,
            "vote_count": 20000,
            "adult": False,
            "genre_ids": [18, 80],
            "original_language": "en",
            "original_title": "The Shawshank Redemption",
            "popularity": 80.0,
            "video": False
        }
    ],
    "total_pages": 1,
    "total_results": 5
}

MOVIE_DETAILS = {
    1: {
        "id": 1,
        "title": "Inception",
        "overview": "A thief who steals corporate secrets through the use of dream-sharing technology is given the inverse task of planting an idea into the mind of a CEO.",
        "release_date": "2010-07-16",
        "poster_path": "/9gk7adHYeDvHkCSEqAvQNLV5Uge.jpg",
        "backdrop_path": "/s3TBrRGB1iav7gFOCNx3H31MoES.jpg",
        "vote_average": 8.8,
        "vote_count": 32000,
        "adult": False,
        "genres": [
            {"id": 28, "name": "Action"},
            {"id": 878, "name": "Science Fiction"},
            {"id": 53, "name": "Thriller"}
        ],
        "original_language": "en",
        "original_title": "Inception",
        "popularity": 100.0,
        "video": False,
        "runtime": 148,
        "status": "Released",
        "tagline": "Your mind is the scene of the crime.",
        "budget": 160000000,
        "revenue": 836836967,
        "homepage": "http://www.inceptionmovie.com/",
        "imdb_id": "tt1375666",
        "belongs_to_collection": None,
        "production_companies": [
            {
                "id": 923,
                "logo_path": "/5UQsZrfbfG2dYJbx8DxfoTr2Bvu.png",
                "name": "Legendary Pictures",
                "origin_country": "US"
            },
            {
                "id": 9996,
                "logo_path": "/3tvBqYsBhxWeHlu62SIJ1el93O7.png",
                "name": "Syncopy",
                "origin_country": "GB"
            }
        ],
        "production_countries": [
            {"iso_3166_1": "GB", "name": "United Kingdom"},
            {"iso_3166_1": "US", "name": "United States of America"}
        ],
        "spoken_languages": [
            {"english_name": "English", "iso_639_1": "en", "name": "English"},
            {"english_name": "Japanese", "iso_639_1": "ja", "name": "日本語"},
            {"english_name": "French", "iso_639_1": "fr", "name": "Français"}
        ]
    },
    2: {
        "id": 2,
        "title": "The Dark Knight",
        "overview": "Batman raises the stakes in his war on crime. With the help of Lt. Jim Gordon and District Attorney Harvey Dent, Batman sets out to dismantle the remaining criminal organizations that plague the streets.",
        "release_date": "2008-07-18",
        "poster_path": "/qJ2tW6WMUDux911r6m7haRef0WH.jpg",
        "backdrop_path": "/hqkIcbrOHL86UncnHIsHVcVmzue.jpg",
        "vote_average": 9.0,
        "vote_count": 28000,
        "adult": False,
        "genres": [
            {"id": 28, "name": "Action"},
            {"id": 80, "name": "Crime"},
            {"id": 18, "name": "Drama"}
        ],
        "original_language": "en",
        "original_title": "The Dark Knight",
        "popularity": 95.0,
        "video": False,
        "runtime": 152,
        "status": "Released",
        "tagline": "Why so serious?",
        "budget": 185000000,
        "revenue": 1004558444,
        "homepage": "http://www.thedarkknight.com/",
        "imdb_id": "tt0468569",
        "belongs_to_collection": {
            "id": 263,
            "name": "The Dark Knight Collection",
            "poster_path": "/bqS2lMgGkuodIXtDILFWTSWDDpa.jpg",
            "backdrop_path": "/xfKnH1u2y8n3RbZ7gFqIbGGlsIK.jpg"
        },
        "production_companies": [
            {
                "id": 9996,
                "logo_path": "/3tvBqYsBhxWeHlu62SIJ1el93O7.png",
                "name": "Syncopy",
                "origin_country": "GB"
            },
            {
                "id": 9993,
                "logo_path": "/2Tc1P3Ac8M479naPp1kYT3izLS5.png",
                "name": "DC Entertainment",
                "origin_country": "US"
            }
        ],
        "production_countries": [
            {"iso_3166_1": "US", "name": "United States of America"},
            {"iso_3166_1": "GB", "name": "United Kingdom"}
        ],
        "spoken_languages": [
            {"english_name": "English", "iso_639_1": "en", "name": "English"},
            {"english_name": "Mandarin", "iso_639_1": "zh", "name": "普通话"}
        ]
    },
    3: {
        "id": 3,
        "title": "Interstellar",
        "overview": "Interstellar chronicles the adventures of a group of explorers who make use of a newly discovered wormhole to surpass the limitations on human space travel and conquer the vast distances involved in an interstellar voyage.",
        "release_date": "2014-11-07",
        "poster_path": "/gEU2QniE6E77NI6lCU6MxlNBvIx.jpg",
        "backdrop_path": "/rAiYTfKGqDCRIIqo664sY9XZIvQ.jpg",
        "vote_average": 8.6,
        "vote_count": 25000,
        "adult": False,
        "genres": [
            {"id": 12, "name": "Adventure"},
            {"id": 18, "name": "Drama"},
            {"id": 878, "name": "Science Fiction"}
        ],
        "original_language": "en",
        "original_title": "Interstellar",
        "popularity": 90.0,
        "video": False,
        "runtime": 169,
        "status": "Released",
        "tagline": "Mankind was born on Earth. It was never meant to die here.",
        "budget": 165000000,
        "revenue": 677471339,
        "homepage": "http://www.interstellarmovie.net/",
        "imdb_id": "tt0816692",
        "belongs_to_collection": None,
        "production_companies": [
            {
                "id": 9996,
                "logo_path": "/3tvBqYsBhxWeHlu62SIJ1el93O7.png",
                "name": "Syncopy",
                "origin_country": "GB"
            },
            {
                "id": 923,
                "logo_path": "/5UQsZrfbfG2dYJbx8DxfoTr2Bvu.png",
                "name": "Legendary Pictures",
                "origin_country": "US"
            }
        ],
        "production_countries": [
            {"iso_3166_1": "GB", "name": "United Kingdom"},
            {"iso_3166_1": "US", "name": "United States of America"}
        ],
        "spoken_languages": [
            {"english_name": "English", "iso_639_1": "en", "name": "English"}
        ]
    },
    4: {
        "id": 4,
        "title": "Pulp Fiction",
        "overview": "A burger-loving hit man, his philosophical partner, a drug-addled gangster's moll and a washed-up boxer converge in this sprawling, comedic crime caper.",
        "release_date": "1994-10-14",
        "poster_path": "/d5iIlFn5s0ImszYzBPb8JPIfbXD.jpg",
        "backdrop_path": "/suaEOtk1N1sgg2MTM7oZd2cfVp3.jpg",
        "vote_average": 8.9,
        "vote_count": 22000,
        "adult": False,
        "genres": [
            {"id": 53, "name": "Thriller"},
            {"id": 80, "name": "Crime"}
        ],
        "original_language": "en",
        "original_title": "Pulp Fiction",
        "popularity": 85.0,
        "video": False,
        "runtime": 154,
        "status": "Released",
        "tagline": "Just because you are a character doesn't mean you have character.",
        "budget": 8000000,
        "revenue": 214179088,
        "homepage": None,
        "imdb_id": "tt0110912",
        "belongs_to_collection": None,
        "production_companies": [
            {
                "id": 14,
                "logo_path": "/m6AHu84oZQxvq7n1rsvMNJIAsMu.png",
                "name": "Miramax",
                "origin_country": "US"
            },
            {
                "id": 59,
                "logo_path": None,
                "name": "A Band Apart",
                "origin_country": "US"
            }
        ],
        "production_countries": [
            {"iso_3166_1": "US", "name": "United States of America"}
        ],
        "spoken_languages": [
            {"english_name": "English", "iso_639_1": "en", "name": "English"},
            {"english_name": "Spanish", "iso_639_1": "es", "name": "Español"},
            {"english_name": "French", "iso_639_1": "fr", "name": "Français"}
        ]
    },
    5: {
        "id": 5,
        "title": "The Shawshank Redemption",
        "overview": "Framed in the 1940s for the double murder of his wife and her lover, upstanding banker Andy Dufresne begins a new life at the Shawshank prison, where he puts his accounting skills to work for an amoral warden.",
        "release_date": "1994-09-23",
        "poster_path": "/q6y0Go1tsGEsmtFryDOJo3dEmqu.jpg",
        "backdrop_path": "/kXfqcdQKsToO0OUXHcrrNCHDBzO.jpg",
        "vote_average": 9.3,
        "vote_count": 20000,
        "adult": False,
        "genres": [
            {"id": 18, "name": "Drama"},
            {"id": 80, "name": "Crime"}
        ],
        "original_language": "en",
        "original_title": "The Shawshank Redemption",
        "popularity": 80.0,
        "video": False,
        "runtime": 142,
        "status": "Released",
        "tagline": "Fear can hold you prisoner. Hope can set you free.",
        "budget": 25000000,
        "revenue": 28341469,
        "homepage": None,
        "imdb_id": "tt0111161",
        "belongs_to_collection": None,
        "production_companies": [
            {
                "id": 97,
                "logo_path": "/7znWcbDd4PcJzJUlSxD0Zpw9Ub5.png",
                "name": "Castle Rock Entertainment",
                "origin_country": "US"
            }
        ],
        "production_countries": [
            {"iso_3166_1": "US", "name": "United States of America"}
        ],
        "spoken_languages": [
            {"english_name": "English", "iso_639_1": "en", "name": "English"}
        ]
    }
}