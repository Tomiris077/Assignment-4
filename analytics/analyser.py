class CountryAnalyser:

    def __init__(self, students):

        self.students = students
        self.result = {}

    def analyse(self):

        country_counts = {}

        for student in self.students:

            country = student['country']

            country_counts[country] = country_counts.get(country, 0) + 1

        sorted_countries = sorted(
            country_counts.items(),
            key=lambda x: x[1],
            reverse=True
        )

        self.result = {
            "total_students": len(self.students),
            "total_countries": len(country_counts),
            "top_3": sorted_countries[:3],
            "all_countries": country_counts
        }

        return self.result

    def print_results(self):

        print("-" * 30)
        print("Country Analysis")
        print("-" * 30)

        print(f"Total countries : {self.result['total_countries']}")

        print("Top 3 Countries:")

        for i, country in enumerate(self.result['top_3'], start=1):

            print(f"{i}. {country[0]} : {country[1]}")

        print("-" * 30)