from log_processor import LogAnalyzer

def test_analyzer_counts_levels():
    analyzer = LogAnalyzer('app.log')
    result = analyzer.analyze()
    assert result['INFO'] == 4
    assert result['ERROR'] == 2
    assert result['WARNING'] == 2