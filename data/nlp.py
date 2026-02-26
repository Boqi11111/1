import pandas as pd
import jieba
from snownlp import SnowNLP

def nlpdemo(df):
    with open('stopword.txt', 'r', encoding='utf-8') as f:
        stopwords = [line.strip() for line in f]

    scores = []
    segmented_comments = []

    for comment in df['评论内容']:
        comment = str(comment)

        words = jieba.cut(comment)
        filtered_words = [word for word in words if word not in stopwords or word in ['没有','非常','不','特别']]

        filtered_text =''.join(filtered_words)
        segmented_comments.append("".join(filtered_words))

        if not filtered_text.strip():
            scores.append(0.5)
        else:
            s = SnowNLP(filtered_text)
            scores.append(s.sentiments)


    df['score'] = scores
    df['segmented'] = segmented_comments

    df.to_csv('nlp.csv', encoding='utf-8', index=False)

if __name__ == '__main__':
    df = pd.read_csv("comment_data.csv")
    nlpdemo(df)
