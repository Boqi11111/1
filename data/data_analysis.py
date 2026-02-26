import pandas as pd
from django.contrib.admin.templatetags.admin_list import results

from config import Config
from sqlalchemy import create_engine

engine = create_engine(f'mysql+pymysql://{Config.DB_USER}:{Config.DB_PASSWORD}@{Config.DB_HOST}/{Config.DB_NAME}?charset=utf8',)


videodata = pd.read_sql_table('videodata', engine)
commentdata = pd.read_sql_table('commentdata', engine)
# print(videodata)
# print(commentdata)


def part1():
    """"
    用户ip数量分析
    """
    resultl = commentdata['userIp'].value_counts().reset_index()
    resultl.columns = ['userIp', 'count']
    # print(resultl)
    resultl.to_sql('part1', engine, if_exists='replace', index=False)

def part2():
    """"
    视频点赞与收藏数量分析
    """
    resultl = videodata[['likeCount','collectCount','description']] \
    .sort_values('likeCount', ascending=False) \
    .head(10)
    resultl['ratio'] = resultl['collectCount'] / resultl['likeCount']
    # print(resultl)
    resultl.to_sql('part2', engine, if_exists='replace', index=False)

def part3():
    """"
    粉丝数量分析
    """
    bins = [0,100,1000,10000,100000,float('inf')]
    labels = ['小于100','小于1000','小于10000','小于100000','大于100000']
    videodata['fansRange'] = pd.cut(videodata['fansCount'], bins=bins, labels=labels)

    result = videodata['fansRange'].value_counts().reset_index()
    result.columns = ['fansCount', 'count']
    result.to_sql('part3', engine, if_exists='replace', index=False)
    print(result)

def part4():
    """"
    粉丝数量排行分析
    """
    videodata_df = videodata[['username','fansCount']]
    result = videodata_df.drop_duplicates('username')
    result = result.sort_values('fansCount', ascending=False)
    result = result.head(10)
    # print(result)
    result.to_sql('part4', engine, if_exists='replace', index=False)


def part5():
    """"
    评论与分享分析
    """
    videodata_df = videodata[['commentCount','shareCount','description']]
    result = videodata_df.sort_values('commentCount', ascending=False)
    result = result.head(10)
    result.to_sql('part5', engine, if_exists='replace', index=False)

if __name__ == '__main__':
    # part1()
    # part2()
    # part3()
    # part4()
    part5()