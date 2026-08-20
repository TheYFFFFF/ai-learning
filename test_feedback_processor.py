from feedback_processor import FeedbackProcessor

def test_feedback_stat():
    processor = FeedbackProcessor('sample_feedback.csv')
    result = processor.stats()
    assert result['total'] == 3
    assert result['avg_length'] == 3.7
    assert result['max_length'] == 5
    assert result['min_length'] == 2