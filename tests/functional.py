import textmatch

def test_simple():
    data1 = {
        'name': ['William Shakespeare', 'Christopher Marlowe']
    }
    data2 = {
        'person': ['Anne Hathaway', 'William Shakespeare']
    }
    results = textmatch.run(
        data1,
        data2
    )
    assert results.to_pydict() == {
        'name': ['William Shakespeare'],
        'person': ['William Shakespeare']
    }

def test_spaces_in_column_names():
    data1 = {
        'name': ['William Shakespeare', 'Christopher Marlowe']
    }
    data2 = {
        'person name': ['Anne Hathaway', 'William Shakespeare']
    }
    results = textmatch.run(
        data1,
        data2
    )
    assert results.to_pydict() == {
        'name': ['William Shakespeare'],
        'person name': ['William Shakespeare']
    }

def test_multiple_columns():
    data1 = {
        'name': ['William Shakespeare', 'Christopher Marlowe'],
        'born': ['1564', '1583']
    }
    data2 = {
        'person': ['Christopher Marlowe', 'William Shakespeare'],
        'birth': ['unknown', '1564']
    }
    results = textmatch.run(
        data1,
        data2
    )
    assert results.to_pydict() == {
        'name': ['William Shakespeare'],
        'born': ['1564'],
        'person': ['William Shakespeare'],
        'birth': ['1564']
    }

def test_multiple_matches():
    data1 = {
        'name': ['Anne Hathaway', 'Anne Hathaway', 'Christopher Marlowe']
    }
    data2 = {
        'person': ['Anne Hathaway', 'Christopher Marlowe', 'Christopher Marlowe']
    }
    results = textmatch.run(
        data1,
        data2
    )
    assert results.to_pydict() == {
        'name': ['Anne Hathaway', 'Anne Hathaway', 'Christopher Marlowe', 'Christopher Marlowe'],
        'person': ['Anne Hathaway', 'Anne Hathaway', 'Christopher Marlowe', 'Christopher Marlowe']
    }

def test_multiple_matches2():
    data1 = {
        'forename': ['William', 'Mary', 'Anne']
    }
    data2 = {
        'firstname': ['Anne', 'Anne', 'Hamlet']
    }
    results = textmatch.run(
        data1,
        data2
    )
    assert results.to_pydict() == {
        'forename': ['Anne', 'Anne'],
        'firstname': ['Anne', 'Anne']
    }

def test_no_matches():
    data1 = {
        'name': ['Anne Hathaway', 'Christopher Marlowe']
    }
    data2 = {
        'person': ['William Shakespeare', 'Someone Else']
    }
    results = textmatch.run(
        data1,
        data2
    )
    assert results.to_pydict() == {
        'name': [],
        'person': []
    }

def test_same_headers():
    data1 = {
        'name': ['Anne Hathaway', 'Christopher Marlowe']
    }
    data2 = {
        'name': ['William Shakespeare', 'Christopher Marlowe']
    }
    results = textmatch.run(
        data1,
        data2
    )
    assert results.to_pydict() == {
        'name_1': ['Christopher Marlowe'],
        'name_2': ['Christopher Marlowe']
    }

def test_fields_specified():
    data1 = {
        'name': ['William Shakespeare', 'Christopher Marlowe'],
        'born': ['1564', '1564']
    }
    data2 = {
        'person': ['William Shakespeare', 'Anne Hathaway'],
        'hometown': ['Stratford-upon-Avon', 'Stratford-upon-Avon']
    }
    results = textmatch.run(
        data1,
        data2,
        matching=[
            {'fields': [{'1': 'name', '2': 'person'}]}
        ]
    )
    assert results.to_pydict() == {
        'name': ['William Shakespeare'],
        'person': ['William Shakespeare'],
        'born': ['1564'],
        'hometown': ['Stratford-upon-Avon']
    }

def test_fields_ordering():
    data1 = {
        'name': ['William Shakespeare', 'Christopher Marlowe'],
        'born': ['1564', '1564']
    }
    data2 = {
        'birth': ['1564', '1556'],
        'person': ['William Shakespeare', 'Anne Hathaway']
    }
    results = textmatch.run(
        data1,
        data2,
        matching=[
            {
                'fields': [
                    {'1': 'name', '2': 'person'},
                    {'1': 'born', '2': 'birth'}
                ]
            }
        ]
    )
    assert results.to_pydict() == {
        'name': ['William Shakespeare'],
        'born': ['1564'],
        'person': ['William Shakespeare'],
        'birth': ['1564']
    }

def test_blocks_simple():
    data1 = {
        'forename': ['William', 'Christopher'],
        'surname': ['Shakespeare', 'Marlowe']
    }
    data2 = {
        'last_name': ['Shakespeare', 'Shakespeare', 'Hathaway'],
        'first_name': ['William', 'John', 'Anne']
    }
    results = textmatch.run(
        data1,
        data2,
        matching=[
            {'fields': [{'1': 'surname', '2': 'last_name'}]},
            {'fields': [{'1': 'forename', '2': 'first_name'}]}
        ]
    )
    assert results.to_pydict() == {
        'forename': ['William'],
        'surname': ['Shakespeare'],
        'last_name': ['Shakespeare'],
        'first_name': ['William']
    }

def test_blocks_with_filtered_ids():
    data1 = {
        'occupation': ['Playwright', 'Actor', 'Playwright', 'Poet', 'Playwright'],
        'name': ['William Shakespeare', 'Richard Burbage', 'Christopher Marlowe', 'John Donne', 'Ben Jonson']
    }
    data2 = {
        'role': ['Playwright', 'Playwright', 'Playwright', 'Playwright', 'Playwright'],
        'person': ['William Shakespeare', 'Thomas Kyd', 'Christopher Marlowe', 'Francis Beaumont', 'Ben Jonson']
    }
    results = textmatch.run(
        data1,
        data2,
        matching=[
            {'fields': [{'1': 'occupation', '2': 'role'}]},
            {'fields': [{'1': 'name', '2': 'person'}]}
        ]
    )
    assert results.to_pydict() == {
        'occupation': ['Playwright', 'Playwright', 'Playwright'],
        'name': ['William Shakespeare', 'Christopher Marlowe', 'Ben Jonson'],
        'role': ['Playwright', 'Playwright', 'Playwright'],
        'person': ['William Shakespeare', 'Christopher Marlowe', 'Ben Jonson']
    }

def test_ignore_case():
    data1 = {
        'name': ['Anne Hathaway', 'Christopher Marlowe']
    }
    data2 = {
        'person': ['william shakespeare', 'christopher marlowe']
    }
    results = textmatch.run(
        data1,
        data2,
        matching=[
            {'ignores': ['case']}
        ]
    )
    assert results.to_pydict() == {
        'name': ['Christopher Marlowe'],
        'person': ['christopher marlowe']
    }

def test_ignore_regex():
    data1 = {
        'name': ['ONE Anne Hathaway', 'TWO Christopher Marlowe']
    }
    data2 = {
        'person': ['THREE Christopher Marlowe', 'FOUR William Shakespeare']
    }
    results = textmatch.run(
        data1,
        data2,
        matching=[
            {'ignores': ['regex=ONE|TWO|THREE|FOUR']}
        ]
    )
    assert results.to_pydict() == {
        'name': ['TWO Christopher Marlowe'],
        'person': ['THREE Christopher Marlowe']
    }

def test_ignore_titles():
    data1 = {
        'name': ['Ms. Anne Hathaway', 'Mr. William Shakespeare']
    }
    data2 = {
        'person': ['Mr. Christopher Marlowe', 'Mrs. Anne Hathaway']
    }
    results = textmatch.run(
        data1,
        data2,
        matching=[
            {'ignores': ['titles']}
        ]
    )
    assert results.to_pydict() == {
        'name': ['Ms. Anne Hathaway'],
        'person': ['Mrs. Anne Hathaway']
    }

def test_ignore_nonlatin():
    data1 = {
        'name': ['Charlotte Brontë', 'Gabriel García Márquez', 'Владимир Ленин']
    }
    data2 = {
        'person': ['Gabriel Garcia Marquez', 'Leo Tolstoy', 'Vladimir Lenin']
    }
    results = textmatch.run(
        data1,
        data2,
        matching=[
            {'ignores': ['nonlatin']}
        ]
    )
    assert results.to_pydict() == {
        'name': ['Gabriel García Márquez', 'Владимир Ленин'],
        'person': ['Gabriel Garcia Marquez', 'Vladimir Lenin']
    }

def test_ignore_nonalpha():
    data1 = {
        'name': ['William, Shakespeare', 'Anne-Hathaway', 'Christopher Marlowe']
    }
    data2 = {
        'person': ['Anne Hathaway!', 'William Shakespeare.']
    }
    results = textmatch.run(
        data1,
        data2,
        matching=[
            {'ignores': ['nonalpha']}
        ]
    )
    assert results.to_pydict() == {
        'name': ['William, Shakespeare', 'Anne-Hathaway'],
        'person': ['William Shakespeare.', 'Anne Hathaway!']
    }

def test_ignore_words_leading():
    data1 = {
        'name': ['William Shakespeare', 'Anne Hathaway']
    }
    data2 = {
        'person': ['Christopher Marlowe', 'Billy Shakespeare']
    }
    results = textmatch.run(
        data1,
        data2,
        matching=[
            {'ignores': ['words-leading']}
        ]
    )
    assert results.to_pydict() == {
        'name': ['William Shakespeare'],
        'person': ['Billy Shakespeare']
    }

def test_ignore_words_tailing():
    data1 = {
        'name': ['William Shakespeare', 'Anne Hathaway']
    }
    data2 = {
        'person': ['Christopher Marlowe', 'William S.']
    }
    results = textmatch.run(
        data1,
        data2,
        matching=[
            {'ignores': ['words-tailing']}
        ]
    )
    assert results.to_pydict() == {
        'name': ['William Shakespeare'],
        'person': ['William S.']
   }

def test_ignore_words_order():
    data1 = {
        'name': ['William Shakespeare', 'Anne Hathaway']
    }
    data2 = {
        'person': ['Anne Hathaway', 'Shakespeare William']
    }
    results = textmatch.run(
        data1,
        data2,
        matching=[
            {'ignores': ['words-order']}
        ]
    )
    assert results.to_pydict() == {
        'name': ['William Shakespeare', 'Anne Hathaway'],
        'person': ['Shakespeare William', 'Anne Hathaway']
    }

def test_ignore_multiples1():
    data1 = {
        'name': ['William Shakespeare', 'Ms Anne Hathaway']
    }
    data2 = {
        'person': ['Pröf William Shakespeare', 'Christopher Marlowe']
    }
    results = textmatch.run(
        data1,
        data2,
        matching=[
            {'ignores': ['nonlatin', 'titles']}
        ]
    )
    assert results.to_pydict() == {
        'name': ['William Shakespeare'],
        'person': ['Pröf William Shakespeare']
    }

def test_ignore_multiples2():
    data1 = {
        'name': ['John Shakespeare', 'Mary Árden']
    }
    data2 = {
        'person': ['Arden, Mary', 'Hathaway, Anne']
    }
    results = textmatch.run(
        data1,
        data2,
        matching=[
            {'ignores': ['nonlatin', 'nonalpha', 'words-order']}
        ]
    )
    assert results.to_pydict() == {
        'name': ['Mary Árden'],
        'person': ['Arden, Mary']
    }

def test_ignore_multiples3():
    data1 = {
        'name': ['EM Forster', 'JD Salinger']
    }
    data2 = {
        'person': ['Harper Lee', 'Fórster, ÉM']
    }
    results = textmatch.run(
        data1,
        data2,
        matching=[
            {'ignores': ['nonlatin', 'nonalpha', 'words-order']}
        ]
    )
    assert results.to_pydict() == {
        'name': ['EM Forster'],
        'person': ['Fórster, ÉM']
    }

def test_ignore_multiples4():
    data1 = {
        'name': ['William Shakespeare', 'Charlotte Brontë']
    }
    data2 = {
        'person': ['BRONTE, CHARLOTTE', 'SHAKESPEARE, WILLIAM']
    }
    results = textmatch.run(
        data1,
        data2,
        matching=[
            {'ignores': ['case', 'nonlatin', 'nonalpha', 'words-order']}
        ]
    )
    assert results.to_pydict() == {
        'name': ['William Shakespeare', 'Charlotte Brontë'],
        'person': ['SHAKESPEARE, WILLIAM', 'BRONTE, CHARLOTTE']
    }

def test_ignore_multiples5():
    data1 = {
        'name': ['William Shakéspeare', 'Christopher Marlowe']
    }
    data2 = {
        'person': ['Anne Hathaway', 'William Shakespeare']
    }
    results = textmatch.run(
        data1,
        data2,
        matching=[
            {'ignores': ['nonalpha', 'nonlatin']}
        ]
    )
    assert results.to_pydict() == {
        'name': ['William Shakéspeare'],
        'person': ['William Shakespeare']
    }

def test_ignore_multiples6():
    data1 = {
        'name': ['Mr William Shakespeare', 'Christopher Marlowe']
    }
    data2 = {
        'person': ['Anne Hathaway', 'William SHAKESPEARE']
    }
    results = textmatch.run(
        data1,
        data2,
        matching=[
            {'ignores': ['case', 'titles']}
        ]
    )
    assert results.to_pydict() == {
        'name': ['Mr William Shakespeare'],
        'person': ['William SHAKESPEARE']
    }

def test_methods_damerau_levenshtein():
    data1 = {
        'name': ['William Shakespeare', 'Anne Hathaway']
    }
    data2 = {
        'person': ['Ann Athawei', 'Will Sheikhspere']
    }
    results = textmatch.run(
        data1,
        data2,
        matching=[
            {'method': 'damerau-levenshtein'}
        ]
    )
    assert results.to_pydict() == {
        'name': ['William Shakespeare', 'Anne Hathaway'],
        'person': ['Will Sheikhspere', 'Ann Athawei']
    }

def test_methods_damerau_levenshtein_no_matches():
    data1 = {
        'name': ['Anne Hathaway', 'Christopher Marlowe']
    }
    data2 = {
        'person': ['William Shakespeare', 'Someone Else']
    }
    results = textmatch.run(
        data1,
        data2,
        matching=[
            {'method': 'damerau-levenshtein'}
        ]
    )
    assert results.to_pydict() == {
        'name': [],
        'person': []
    }

def test_methods_damerau_levenshtein_fields():
    data1 = {
        'name': ['William Shakespeare', 'Christopher Marlowe'],
        'address': ['Henley Street', 'Corpus Christi'],
        'born': ['5164', '1564']
    }
    data2 = {
        'birth': ['1564', '1556'],
        'person': ['Will Sheikhspere', 'Anne Hathaway'],
        'location': ['Henley Street', 'Cottage Lane']
    }
    results = textmatch.run(
        data1,
        data2,
        matching=[
            {
                'fields': [
                    {'1': 'name', '2': 'person'},
                    {'1': 'address', '2': 'location'}
                ],
                'method': 'damerau-levenshtein'
            }
        ]
    )
    assert results.to_pydict() == {
        'name': ['William Shakespeare'],
        'address': ['Henley Street'],
        'born': ['5164'],
        'birth': ['1564'],
        'person': ['Will Sheikhspere'],
        'location': ['Henley Street']
    }

def test_methods_damerau_levenshtein_ignore_case():
    data1 = {
        'name': ['shakespeare']
    }
    data2 = {
        'person': ['SHAKESPEARE']
    }
    results = textmatch.run(
        data1,
        data2,
        matching=[
            {'method': 'damerau-levenshtein', 'ignores': ['case']}
        ]
    )
    assert results.to_pydict() == {
        'name': ['shakespeare'],
        'person': ['SHAKESPEARE']
    }

def test_methods_ratcliff_obershelp():
    data1 = {
        'name': ['William Shakespeare', 'Anne Hathaway']
    }
    data2 = {
        'person': ['Ann Athawei', 'Will Sheikhspere']
    }
    results = textmatch.run(
        data1,
        data2,
        matching=[
            {'method': 'ratcliff-obershelp'}
        ]
    )
    assert results.to_pydict() == {
        'name': ['William Shakespeare', 'Anne Hathaway'],
        'person': ['Will Sheikhspere', 'Ann Athawei']
    }

def test_methods_partial_ratcliff_obershelp():
    data1 = {
        'name': ['Shakespeare', 'William Wordsworth']
    }
    data2 = {
        'person': ['William Shakespeare']
    }
    results = textmatch.run(
        data1,
        data2,
        matching=[
            {'method': 'partial-ratcliff-obershelp'}
        ]
    )
    assert results.to_pydict() == {
        'name': ['Shakespeare'],
        'person': ['William Shakespeare']
    }

def test_methods_tokenset_ratcliff_obershelp():
    data1 = {
        'name': ['William Shakespeare']
    }
    data2 = {
        'person': ['The playwright known as Shakespeare, William']
    }
    results = textmatch.run(
        data1,
        data2,
        matching=[
            {'method': 'tokenset-ratcliff-obershelp'}
        ]
    )
    assert results.to_pydict() == {
        'name': ['William Shakespeare'],
        'person': ['The playwright known as Shakespeare, William']
    }

def test_methods_tokenset_partial_ratcliff_obershelp():
    data1 = {
        'name': ['William Shakespeare']
    }
    data2 = {
        'person': ['William - the playwright known as Shakspere']
    }
    results = textmatch.run(
        data1,
        data2,
        matching=[
            {'method': 'tokenset-partial-ratcliff-obershelp'}
        ]
    )
    assert results.to_pydict() == {
        'name': ['William Shakespeare'],
        'person': ['William - the playwright known as Shakspere']
    }

def test_methods_jaro_winkler():
    data1 = {
        'name': ['William Shakespeare', 'Christopher Marlowe']
    }
    data2 = {
        'person': ['Chris Barlow', 'Willy Shake-Spear']
    }
    results = textmatch.run(
        data1,
        data2,
        matching=[
            {'method': 'jaro-winkler'}
        ]
    )
    assert results.to_pydict() == {
        'name': ['William Shakespeare', 'Christopher Marlowe'],
        'person': ['Willy Shake-Spear', 'Chris Barlow']
    }

def test_methods_jaro_winkler_no_matches():
    data1 = {
        'name': ['Anne Hathaway', 'Christopher Marlowe']
    }
    data2 = {
        'person': ['William Shakespeare', 'Someone Else']
    }
    results = textmatch.run(
        data1,
        data2,
        matching=[
            {'method': 'jaro-winkler'}
        ]
    )
    assert results.to_pydict() == {
        'name': [],
        'person': []
    }

def test_methods_double_metaphone():
    data1 = {
        'name': ['William Shakespeare', 'Anne Hathaway']
    }
    data2 = {
        'person': ['Ann Hathaweii', 'Will Sheikhspere']
    }
    results = textmatch.run(
        data1,
        data2,
        matching=[
            {'method': 'double-metaphone'}
        ]
    )
    assert results.to_pydict() == {
        'name': ['Anne Hathaway'],
        'person': ['Ann Hathaweii']
    }

def test_methods_double_metaphone_no_matches():
    data1 = {
        'name': ['Anne Hathaway', 'Christopher Marlowe']
    }
    data2 = {
        'person': ['William Shakespeare', 'Someone Else']
    }
    results = textmatch.run(
        data1,
        data2,
        matching=[
            {'method': 'double-metaphone'}
        ]
    )
    assert results.to_pydict() == {
        'name': [],
        'person': []
    }

def test_methods_multiple1():
    data1 = {
        'forename': ['William', 'Mary', 'Anne'],
        'surname': ['Shakespeare', 'Arden', 'Hathaway']
    }
    data2 = {
        'lastname': ['Athawei', 'Hathaway', 'Hathaway', 'Whateley'],
        'firstname': ['Anne', 'Hamnet', 'Ann', 'Anne']
    }
    results = textmatch.run(
        data1,
        data2,
        matching=[
            {
                'fields': [{'1': 'forename', '2': 'firstname'}],
                'method': 'double-metaphone'
            },
            {
                'fields': [{'1': 'surname', '2': 'lastname'}],
                'method': 'literal'
            }
        ]
    )
    assert results.to_pydict() == {
        'forename': ['Anne'],
        'surname': ['Hathaway'],
        'lastname': ['Hathaway'],
        'firstname': ['Ann']
    }

def test_methods_multiple2():
    data1 = {
        'forename': ['William', 'Mary', 'Anne', 'William'],
        'surname': ['Shakespeare', 'Arden', 'Hathaway', 'Sheikhspere'],
        'country': ['UK', 'UK', 'USA', 'USA']
    }
    data2 = {
        'residence': ['UK', 'UK', 'UK', 'UK'],
        'lastname': ['Athawei', 'Sheikhspere', 'Hathaway', 'Whateley'],
        'firstname': ['Ann', 'William', 'Anne', 'Anne']
    }
    results = textmatch.run(
        data1,
        data2,
        matching=[
            {
                'fields': [
                    {'1': 'country', '2': 'residence'}
                ],
                'method': 'literal'
            },
            {
                'fields': [
                    {'1': 'forename', '2': 'firstname'},
                    {'1': 'surname', '2': 'lastname'}
                ],
                'method': 'damerau-levenshtein'
            }
        ]
    )
    assert results.to_pydict() == {
        'forename': ['William'],
        'surname': ['Shakespeare'],
        'country': ['UK'],
        'residence': ['UK'],
        'lastname': ['Sheikhspere'],
        'firstname': ['William']
    }

def test_output():
    data1 = {
        'Person Name': ['William Shakespeare', 'Christopher Marlowe'],
        'born': ['1564', '1583']
    }
    data2 = {
        'person': ['Anne Hathaway', 'William Shakespeare'],
        'death': ['1623', '1616']
    }
    results = textmatch.run(
        data1,
        data2,
        matching=[
            {'fields': [{'1': 'Person Name', '2': 'person'}]}
        ],
        output=['1*', '2.death', 'degree']
    )
    assert results.to_pydict() == {
        'Person Name': ['William Shakespeare'],
        'born': ['1564'],
        'death': ['1616'],
        'degree': ['1.0']
    }

def test_output_pairwise():
    data1 = {
        'Person Name': ['William Shakespeare', 'Christopher Marlowe'],
        'born': ['1564', '1583']
    }
    data2 = {
        'person': ['Anne Hathaway', 'Wiliam Shakspeare'],
        'death': ['1623', '1616']
    }
    results = textmatch.run(
        data1,
        data2,
        matching=[
            {
                'fields': [
                    {'1': 'Person Name', '2': 'person'}
                ],
                'method': 'damerau-levenshtein'
            }
        ],
        output=['1*', '2.death', 'degree']
    )
    assert results.to_pydict() == {
        'Person Name': ['William Shakespeare'],
        'born': ['1564'],
        'death': ['1616'],
        'degree': ['0.8947368']
    }

def test_output_blocks():
    data1 = {
        'forename': ['William', 'Christopher'],
        'surname': ['Shakespeare', 'Marlowe']
    }
    data2 = {
        'last_name': ['Shakespeare', 'Shakespeare', 'Hathaway'],
        'first_name': ['William', 'John', 'Anne']
    }
    results = textmatch.run(
        data1,
        data2,
        matching=[
            {
                'fields': [{'1': 'surname', '2': 'last_name'}]
            },
            {
                'fields': [{'1': 'forename', '2': 'first_name'}]
            }
        ],
        output=['1*', 'degree']
    )
    assert results.to_pydict() == {
        'forename': ['William'],
        'surname': ['Shakespeare'],
        'degree': ['1.0; 1.0']
    }

def test_join_left_outer():
    data1 = {
        'name': ['William Shakespeare', 'Christopher Marlowe']
    }
    data2 = {
        'person': ['Anne Hathaway', 'William Shakespeare']
    }
    results = textmatch.run(
        data1,
        data2,
        join='left-outer'
    )
    assert results.to_pydict() == {
        'name': ['William Shakespeare', 'Christopher Marlowe'],
        'person': ['William Shakespeare', None]
    }

def test_join_right_outer():
    data1 = {
        'name': ['William Shakespeare', 'Christopher Marlowe']
    }
    data2 = {
        'person': ['Anne Hathaway', 'William Shakespeare']
    }
    results = textmatch.run(
        data1,
        data2,
        join='right-outer'
    )
    assert results.to_pydict() == {
        'name': ['William Shakespeare', None],
        'person': ['William Shakespeare', 'Anne Hathaway']
    }

def test_join_full_outer():
    data1 = {
        'name': ['William Shakespeare', 'Christopher Marlowe']
    }
    data2 = {
        'person': ['Anne Hathaway', 'William Shakespeare']
    }
    results = textmatch.run(
        data1,
        data2,
        join='full-outer'
    )
    assert results.to_pydict() == {
        'name': ['William Shakespeare', 'Christopher Marlowe', None],
        'person': ['William Shakespeare', None, 'Anne Hathaway']
    }
def test_combiner_fellegi_sunter():
    data1 = {
        'forename': ['William', 'Christopher', 'Anne'],
        'surname': ['Shakespeare', 'Marlowe', 'Hathaway']
    }
    data2 = {
        'first_name': ['William', 'Anne', 'Kit'],
        'last_name': ['Shakespeare', 'Hathaway', 'Marlo']
    }
    results = textmatch.run(
        data1, data2,
        matching=[{
            'fields': [
                {'1': 'forename', '2': 'first_name'},
                {'1': 'surname', '2': 'last_name'}
            ],
            'method': 'jaro-winkler',
            'combiner': 'fellegi-sunter',
            'threshold': 0.5
        }],
        output=['1*', '2*', 'degree']
    )
    assert len(results) >= 1
    names = results.to_pydict()['forename']
    assert 'Anne' in names

def test_combiner_fellegi_sunter_with_damerau_levenshtein():
    data1 = {
        'forename': ['William', 'Anne'],
        'surname': ['Shakespeare', 'Hathaway']
    }
    data2 = {
        'first_name': ['William', 'Anne'],
        'last_name': ['Shakespeare', 'Hathaway']
    }
    results = textmatch.run(
        data1, data2,
        matching=[{
            'fields': [
                {'1': 'forename', '2': 'first_name'},
                {'1': 'surname', '2': 'last_name'}
            ],
            'method': 'damerau-levenshtein',
            'combiner': 'fellegi-sunter',
            'threshold': 0.5
        }]
    )
    assert len(results) == 2

def test_combiner_minimum():
    data1 = {
        'forename': ['William', 'Anne'],
        'surname': ['Shakespeare', 'Hathaway']
    }
    data2 = {
        'first_name': ['Willy', 'Anne'],
        'last_name': ['Shakespeare', 'Xyzzy']
    }
    results = textmatch.run(
        data1, data2,
        matching=[{
            'fields': [
                {'1': 'forename', '2': 'first_name'},
                {'1': 'surname', '2': 'last_name'}
            ],
            'method': 'jaro-winkler',
            'combiner': 'minimum',
            'threshold': 0.6
        }]
    )
    assert results.to_pydict()['forename'] == ['William']

def test_combiner_mean():
    data1 = {
        'forename': ['William'],
        'surname': ['Shakespeare']
    }
    data2 = {
        'first_name': ['William'],
        'last_name': ['Shakespeare']
    }
    results = textmatch.run(
        data1, data2,
        matching=[{
            'fields': [
                {'1': 'forename', '2': 'first_name'},
                {'1': 'surname', '2': 'last_name'}
            ],
            'method': 'jaro-winkler',
            'combiner': 'mean'
        }],
        output=['1*', '2*', 'degree']
    )
    assert results.to_pydict()['degree'] == ['1.0']

def test_combiner_merge():
    data1 = {
        'forename': ['John Paul', 'Neil'],
        'surname': ['Jones', 'Armstrong']
    }
    data2 = {
        'name': ['John Jones', 'Neil Alden Armstrong']
    }
    results = textmatch.run(
        data1, data2,
        matching=[{
            'fields': [
                {'1': 'forename', '2': 'name'},
                {'1': 'surname', '2': 'name'}
            ],
            'method': 'ratcliff-obershelp',
            'combiner': 'merge',
            'threshold': 0.7
        }]
    )
    assert results.to_pydict() == {
        'forename': ['John Paul', 'Neil'],
        'surname': ['Jones', 'Armstrong'],
        'name': ['John Jones', 'Neil Alden Armstrong']
    }

def test_combiner_merge_tokenset():
    data1 = {
        'forename': ['John Paul'],
        'surname': ['Jones']
    }
    data2 = {
        'forename': ['John'],
        'surname': ['Paul Jones']
    }
    results = textmatch.run(
        data1, data2,
        matching=[{
            'fields': [
                {'1': 'forename', '2': 'forename'},
                {'1': 'surname', '2': 'surname'}
            ],
            'method': 'tokenset-ratcliff-obershelp',
            'combiner': 'merge'
        }],
        output=['degree']
    )
    assert results.to_pydict()['degree'] == ['1.0']

def test_combiner_merge_two_to_one():
    data1 = {
        'forename': ['Arthur Conan', 'Marie'],
        'surname': ['Doyle', 'Curie']
    }
    data2 = {
        'name': ['Sir Arthur Conan Doyle', 'Maria Salomea Skłodowska-Curie']
    }
    results = textmatch.run(
        data1, data2,
        matching=[{
            'fields': [
                {'1': 'forename', '2': 'name'},
                {'1': 'surname', '2': 'name'}
            ],
            'method': 'jaro-winkler',
            'combiner': 'merge'
        }],
        output=['1*', '2*', 'degree']
    )
    assert len(results) == 1
    assert results.to_pydict()['name'] == ['Sir Arthur Conan Doyle']

def test_combiner_fellegi_sunter_two_to_one():
    data1 = {
        'forename': ['Marie', 'David'],
        'surname': ['Curie', 'Livingstone'],
        'location': ['Warsaw', 'Blantyre'],
        'born': ['1867', '1813']
    }
    data2 = {
        'name': ['Maria Salomea Skłodowska-Curie', 'David Stanley'],
        'location': ['Paris', 'Denbigh'],
        'born': ['1867', '1841']
    }
    results = textmatch.run(
        data1, data2,
        matching=[{
            'fields': [
                {'1': 'forename', '2': 'name', 'method': 'partial-ratcliff-obershelp'},
                {'1': 'surname', '2': 'name', 'method': 'partial-ratcliff-obershelp'},
                {'1': 'location', '2': 'location'},
                {'1': 'born', '2': 'born'}
            ],
            'method': 'jaro-winkler',
            'combiner': 'fellegi-sunter'
        }],
        output=['1*', '2*', 'degree']
    )
    assert len(results) == 1
    assert results.to_pydict()['forename'] == ['Marie']

def test_combiner_default_backward_compatible():
    data1 = {
        'name': ['William Shakespeare', 'Christopher Marlowe'],
        'address': ['Henley Street', 'Corpus Christi'],
        'born': ['5164', '1564']
    }
    data2 = {
        'birth': ['1564', '1556'],
        'person': ['Will Sheikhspere', 'Anne Hathaway'],
        'location': ['Henley Street', 'Cottage Lane']
    }
    results = textmatch.run(
        data1, data2,
        matching=[{
            'fields': [
                {'1': 'name', '2': 'person'},
                {'1': 'address', '2': 'location'}
            ],
            'method': 'damerau-levenshtein'
        }]
    )
    assert results.to_pydict() == {
        'name': ['William Shakespeare'],
        'address': ['Henley Street'],
        'born': ['5164'],
        'birth': ['1564'],
        'person': ['Will Sheikhspere'],
        'location': ['Henley Street']
    }

def test_combiner_invalid():
    import pytest
    with pytest.raises(Exception, match='combiner does not exist'):
        textmatch.run(
            {'name': ['a']}, {'name': ['a']},
            matching=[{'method': 'jaro-winkler', 'combiner': 'invalid'}]
        )

def test_combiner_with_non_combinable_method():
    import pytest
    with pytest.raises(Exception, match='cannot be used with'):
        textmatch.run(
            {'name': ['a']}, {'name': ['a']},
            matching=[{'method': 'literal', 'combiner': 'minimum'}]
        )

def test_combiner_fellegi_sunter_per_field_methods():
    data1 = {
        'forename': ['William', 'Christopher', 'Anne'],
        'surname': ['Shakespeare', 'Marlowe', 'Hathaway']
    }
    data2 = {
        'first_name': ['William', 'Anne', 'Kit'],
        'last_name': ['Shakespeare', 'Hathaway', 'Marlo']
    }
    results = textmatch.run(
        data1, data2,
        matching=[{
            'fields': [
                {'1': 'forename', '2': 'first_name', 'method': 'jaro-winkler'},
                {'1': 'surname', '2': 'last_name', 'method': 'damerau-levenshtein'}
            ],
            'method': 'jaro-winkler',
            'combiner': 'fellegi-sunter',
            'threshold': 0.5
        }],
        output=['1*', '2*', 'degree']
    )
    assert len(results) >= 1
    names = results.to_pydict()['forename']
    assert 'Anne' in names

def test_combiner_fellegi_sunter_per_field_methods_partial():
    data1 = {
        'forename': ['William', 'Anne'],
        'surname': ['Shakespeare', 'Hathaway']
    }
    data2 = {
        'first_name': ['William', 'Anne'],
        'last_name': ['Shakespeare', 'Hathaway']
    }
    results = textmatch.run(
        data1, data2,
        matching=[{
            'fields': [
                {'1': 'forename', '2': 'first_name'},
                {'1': 'surname', '2': 'last_name', 'method': 'damerau-levenshtein'}
            ],
            'method': 'jaro-winkler',
            'combiner': 'fellegi-sunter',
            'threshold': 0.5
        }]
    )
    assert len(results) == 2

def test_per_field_methods_without_fellegi_sunter():
    import pytest
    with pytest.raises(Exception, match='per-field methods can only be used with the Fellegi-Sunter combiner'):
        textmatch.run(
            {'name': ['a'], 'city': ['b']},
            {'name': ['a'], 'city': ['b']},
            matching=[{
                'fields': [
                    {'1': 'name', '2': 'name', 'method': 'jaro-winkler'},
                    {'1': 'city', '2': 'city'}
                ],
                'method': 'damerau-levenshtein',
                'combiner': 'minimum'
            }]
        )

def test_per_field_methods_non_combinable():
    import pytest
    with pytest.raises(Exception, match='cannot be used as a per-field method'):
        textmatch.run(
            {'name': ['a'], 'city': ['b']},
            {'name': ['a'], 'city': ['b']},
            matching=[{
                'fields': [
                    {'1': 'name', '2': 'name', 'method': 'literal'},
                    {'1': 'city', '2': 'city'}
                ],
                'method': 'jaro-winkler',
                'combiner': 'fellegi-sunter'
            }]
        )
