# Lesson 28: Recurrent step (sequences) - the same idea with the real library
# Reference code: needs the packages below and (for LLM calls) an API key.

# LSTM = a recurrent layer with gates that control what to remember
rnn = nn.LSTM(input_size=3, hidden_size=4, batch_first=True)
