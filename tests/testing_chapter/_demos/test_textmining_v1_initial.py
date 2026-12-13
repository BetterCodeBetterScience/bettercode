from bettercode.testing.textmining_v1 import get_PubMedIDs_for_query


def test_get_PubMedIDs_for_query_check_valid():
    query = "friston-k AND 'free energy'"
    ids = get_PubMedIDs_for_query(query)

    # make sure that a list is returned
    assert isinstance(ids, list)
    # make sure the list is not empty
    assert len(ids) > 0


def test_get_PubMedIDs_for_query_check_empty():
    query = "friston-k AND 'fizzbuzz'"
    ids = get_PubMedIDs_for_query(query)

    # make sure that a list is returned
    assert isinstance(ids, list)
    # make sure the resulting list is empty
    assert len(ids) == 0
