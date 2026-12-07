from data import CountyDemographics
POPULATION_KEY = "2014 Population"
POVERTY_KEY = "Persons Below Poverty Level"

def _sub_population(counties: list[CountyDemographics], attribute: str, key: str) -> float:
    total = 0.0
    for county in counties:
        category = getattr(county, attribute)
        if key in category:
            total += county.population[POPULATION_KEY] * category[key] / 100
    return total

def _percent(counties: list[CountyDemographics], attribute: str, key: str) -> float:
    total = population_total(counties)
    if total == 0:
        return 0.0
    return 100 * _sub_population(counties, attribute, key) / total

def _greater_than(counties: list[CountyDemographics], attribute : str, key: str, threshold: float) -> list(CountyDemographics):
    result = []
    for county in counties:
        category = getattr(county, attribute)
        if key in category and category[key] > threshold:
            result.append(county)
    return result

def _less_than(counties: list[CountyDemographics], attribute: str, key: str, threshold: float) -> list[CountyDemographics]:
    result = []
    for county in counties:
        category = getattr(county, attribute)
        if key in category and category[key] < threshold:
            result.append(county)
    return result

#purpose: get the total population from 2014
#input is the list from countydemographics
# Output is the sum all the counties in the 2014 population
def population_total(counties: list[CountyDemographics]) -> int:
    total = 0
    for county in counties:
        total += county.population[POPULATION_KEY]
    return total

# purpose: get the counties from the selected state
# input: a list of counties
# Output: the counties that match the state
def filter_by_state(counties: list[CountyDemographics], state: str) -> list[CountyDemographics]:
    result = []
    for county in counties:
        if county.state == state:
            result.append(county)
    return result

# purpose: finds an estimation of how many people are in the education category
# input: a list of counties and education key
# Output:total of all of the people who fall under the education key
def population_by_education(counties: list[CountyDemographics], education: str) -> float:
    return _sub_population(counties, "education", education)

# purpose: finds the people in a specific ethnicity
# input: list of counties and ethnicity key
# Output: total of people in that ethnicity
def population_by_ethnicity(counties: list[CountyDemographics], ethnicity: str) -> float:
    return _sub_population(counties, "ethnicities", ethnicity)

# purpose: finds how many people fall under the poverty level line
# input: list of counties
# Output: total people who fall under the poverty line
def population_below_poverty_level(counties: list[CountyDemographics]) -> float:
    return _sub_population(counties, "income", POVERTY_KEY)

# purpose: percent of people who fall under the education category
# input: a list of counties and education key
# Output:percentage of people who fall under the education cagegory
def percent_by_education(counties: list[CountyDemographics], education: str) -> float:
    total = population_total(counties)
    if total == 0:
        return 0.0
    return population_by_education(counties, education) / total * 100

# purpose: percentage of people in an ethnicity category
# input: list of counties and ethnicity key
# Output: percentage of people in that ethnicity
def percent_by_ethnicity(counties: list[CountyDemographics], ethnicity: str) -> float:
    total = population_total(counties)
    if total == 0:
        return 0.0
    return population_by_ethnicity(counties, ethnicity) / total * 100

# purpose: average percentage of people under the poverty level
# input: list of counties and poverty key
# Output: percentage of people under poverty level
def percent_below_poverty_level(counties: list[CountyDemographics]) -> float:
    total = population_total(counties)
    if total == 0:
        return 0.0
    return population_below_poverty_level(counties) / total * 100

# purpose: counties with a percentage higher than the threshold
# input: list of counties with an education key and threshold
# Output:list of counties above that threshold
def education_greater_than(counties: list[CountyDemographics], education: str, threshold: float) -> list[CountyDemographics]:
    result = []
    for county in counties:
        if education in county.education and county.education[education] > threshold:
            result.append(county)
    return result

# purpose: counties with a lower percantage of threshold
# input: counties, education key and threshold
# Output: list of counties under that threshold
def education_less_than(counties: list[CountyDemographics], education: str, threshold: float) -> list[CountyDemographics]:
    result = []
    for county in counties:
        if education in county.education and county.education[education] < threshold:
            result.append(county)
    return result

# purpose: finds counties who are above the ethnicity threshold
# input: counties, ethnicity key, and threshold
# Output: list of counties above the threshold
def ethnicity_greater_than(counties: list[CountyDemographics], ethnicity: str, threshold: float) -> list[CountyDemographics]:
    result = []
    for county in counties:
        if ethnicity in county.ethnicities and county.ethnicities[ethnicity] > threshold:
            result.append(county)
    return result

# purpose: finds counties with ethnicty under the threshold
# input: counties, ethnicity key, and threshold
# Output:list of counties under that threshold
def ethnicity_less_than(counties: list[CountyDemographics], ethnicity: str, threshold: float) -> list[CountyDemographics]:
    result = []
    for county in counties:
        if ethnicity in county.ethnicities and county.ethnicities[ethnicity] < threshold:
            result.append(county)
    return result

# purpose: find counties that have a poverty percentage above a threshold
# input: counties and threshold
# Output:list of counties above that threshold
def below_poverty_level_greater_than(counties: list[CountyDemographics], threshold: float) -> list[CountyDemographics]:
    result = []
    for county in counties:
        if county.income[POVERTY_KEY] > threshold:
            result.append(county)
    return result

# purpose: find counties who are under that threshold
# input: counties and threshold
# Output: list of counties under that threshold
def below_poverty_level_less_than(counties: list[CountyDemographics], threshold: float) -> list[CountyDemographics]:
    result = []
    for county in counties:
        if county.income[POVERTY_KEY] < threshold:
            result.append(county)
    return result