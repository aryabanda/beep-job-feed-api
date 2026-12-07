from jobfeed.feed import load, search, is_fresher

jobs = load()


def test_default_fresher_only():
    results = search(jobs)
    assert len(results) > 0
    assert all(is_fresher(job) for job in results)


def test_city_filter():
    results = search(jobs, city="Pune")
    assert len(results) > 0
    assert all(job["city"] == "Pune" for job in results)


def test_city_case_insensitive():
    assert search(jobs, city="PUNE") == search(jobs, city="pune")


def test_city_alias():
    assert search(jobs, city="Bangalore") == search(jobs, city="Bengaluru")


def test_role_partial_match():
    results = search(jobs, role_contains="analyst")
    assert len(results) > 0
    assert all("analyst" in job["title"].lower() for job in results)


def test_role_case_insensitive():
    assert search(jobs, role_contains="ANALYST") == search(
        jobs, role_contains="analyst"
    )


def test_combined_filters():
    results = search(jobs, city="Pune", role_contains="analyst")
    assert len(results) > 0

    for job in results:
        assert job["city"] == "Pune"
        assert "analyst" in job["title"].lower()
        assert is_fresher(job)


def test_all_experience_levels():
    results = search(jobs, fresher_only=False)
    assert len(results) > len(search(jobs))
    assert any(not is_fresher(job) for job in results)


def test_no_matching_jobs():
    assert search(jobs, city="UnknownCity") == []


def test_empty_dataset():
    assert search([]) == []


def test_newest_first():
    results = search(jobs)
    dates = [job["posted_on"] for job in results]
    assert dates == sorted(dates, reverse=True)


def test_no_duplicate_jobs():
    results = search(jobs)

    keys = [
        (
            job["company"].strip().lower(),
            job["title"].strip().lower(),
            job["city"].lower()
        )
        for job in results
    ]

    assert len(keys) == len(set(keys))


def test_original_data_unchanged():
    from copy import deepcopy

    original = deepcopy(jobs)
    search(jobs)
    assert jobs == original