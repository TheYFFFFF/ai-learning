from csv_processor import CsvProcessor

def test_analyze_counts_levels():
    processor = CsvProcessor('data.csv')
    result = processor.analyze()
    assert result['INFO'] == 2
    assert result['ERROR'] == 1
    assert result['WARNING'] == 1