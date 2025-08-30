import pandas as pd
import matplotlib.pyplot as plt

qa = pd.read_csv('cleaned/qa.csv')
answer = pd.read_csv('cleaned/answer.csv')
question = pd.read_csv('cleaned/questions.csv')
tags = pd.read_csv('cleaned/tags.csv')
user_badge = pd.read_csv('cleaned/user.csv')
user = pd.read_csv('cleaned/u.csv')

# Q1:
accepted_answers = qa[qa['accepted'] == 1]
non_accepted_answers = qa[qa['accepted'] == 0]
accepted_questions = question[question['Id'].isin(accepted_answers['QId'])]
non_accepted_questions = question[question['Id'].isin(non_accepted_answers['QId'])]
mean_accepted = accepted_questions['ViewCount'].mean()
mean_non_accepted = non_accepted_questions['ViewCount'].mean()

plt.bar(['Accepted Answers', 'Non-Accepted Answers'], [mean_accepted, mean_non_accepted],
        color=['skyblue', 'yellow'])
plt.xlabel('Answer Status')
plt.ylabel('Average View Count')
plt.title('Q1')
plt.show()

# Q2:
plt.figure(figsize=(10, 6))
plt.scatter(question['CommentCount'], question['ViewCount'], alpha=0.5)
plt.xlabel('Comment Count')
plt.ylabel('View Count')
plt.title('View Count and Comment Count')
plt.show()

# Q3:
qa3 = pd.merge(qa, question[['FavoriteCount', 'Id']], how='inner', left_on='QId', right_on='Id')
qa4 = pd.merge(answer[['Score', 'Id']], qa3, how='inner', left_on='Id', right_on='AId')
qa4 = qa4.groupby(['QId', 'FavoriteCount'])['Score'].sum().reset_index()

plt.figure(figsize=(10, 6))
plt.scatter(qa4['FavoriteCount'], qa4['Score'], alpha=0.5)
plt.xlabel('Question Like Count')
plt.ylabel('Answer Like Count')
plt.title('Correlation between Question Like Count and Answer Like Count')
plt.show()

# Q4
high_reputation_users = user[user['Reputation'] > user['Reputation'].median()]
normal_users = user[user['Reputation'] <= user['Reputation'].median()]
high_reputation_answers = answer[answer['OwnerUserId'].isin(high_reputation_users['Id'])]
normal_users_answers = answer[answer['OwnerUserId'].isin(normal_users['Id'])]
high_reputation_qa = qa[qa['AId'].isin(high_reputation_answers['Id'])]
normal_users_qa = qa[qa['AId'].isin(normal_users_answers['Id'])]
high_reputation_questions = question[question['Id'].isin(high_reputation_qa['QId'])]
normal_users_questions = question[question['Id'].isin(normal_users_qa['QId'])]
result_hr = high_reputation_questions['FavoriteCount'].sum()
result_nr = normal_users_questions['FavoriteCount'].sum()

plt.figure(figsize=(10, 6))
plt.bar(['High Reputation Answers', 'Normal User Answers'], [result_hr, result_nr], color=['green', 'blue'])
plt.xlabel('Answer Type')
plt.ylabel('Average Like Count')
plt.title('Average Like Count for Questions Answered by High Reputation Users')
plt.show()

# Q5
closed_questions = question[question['ClosedDate'].notna()]
open_questions = question[question['ClosedDate'].isna()]
closed_answers = qa[qa['QId'].isin(closed_questions['Id'])]
open_answers = qa[qa['QId'].isin(open_questions['Id'])]
high_reputation_closed_answers = answer[(answer['Id'].isin(closed_answers['AId'])) &
                                        (answer['OwnerUserId'].isin(high_reputation_users['Id']))]
high_reputation_open_answers = answer[(answer['Id'].isin(open_answers['AId'])) &
                                      (answer['OwnerUserId'].isin(high_reputation_users['Id']))]
result_closed = high_reputation_closed_answers['Id'].nunique()
result_open = high_reputation_open_answers['Id'].nunique()

plt.figure(figsize=(10, 6))
plt.bar(['Closed Questions', 'Open Questions'], [result_closed, result_open],
        color=['red', 'orange'])
plt.xlabel('Question Type')
plt.ylabel('Number of Questions')
plt.title('Number of Questions Answered by High Reputation Users')
plt.show()

# Q6:
badge_counts = user_badge.groupby('UserId').size().reset_index(name='BadgeCount')
user = user.merge(badge_counts, left_on='Id', right_on='UserId', how='left').fillna(0)
result_6 = user[['BadgeCount', 'Reputation']].corr()

print("Correlation between badge count and reputation:", result_6)

plt.figure(figsize=(10, 6))
plt.scatter(user['BadgeCount'], user['Reputation'], alpha=0.5)
plt.xlabel('Badge Count')
plt.ylabel('Reputation')
plt.title('Correlation between Badge Count and Reputation')
plt.show()

# Q7:
qa7 = qa.merge(answer[['Id', 'CreationDate']], left_on='AId', right_on='Id', how='inner')
qa7 = qa7.merge(question[['Id', 'CreationDate']], left_on='QId', right_on='Id', how='inner')
qa7['ADate'] = pd.to_datetime(qa7['CreationDate_x'], format='ISO8601')
qa7['QDate'] = pd.to_datetime(qa7['CreationDate_y'], format='ISO8601')
qa7['ResponseTime'] = (qa7['ADate'] - qa7['QDate']).dt.total_seconds()
res0 = qa7[qa7['accepted'] == 0]['ResponseTime'].mean()
res1 = qa7[qa7['accepted'] == 1]['ResponseTime'].mean()

plt.figure(figsize=(10, 6))
plt.bar(['accepted', 'not accepted'], [res1, res0], color=['red', 'orange'])
plt.xlabel('Answer Accepted')
plt.ylabel('Response Time (seconds)')
plt.title('Correlation between Response Time and Answer Acceptance')
plt.show()


# Q8:
answer_counts = qa.groupby('QId').size().reset_index(name='AnswerCount')
qa8 = question[['Id', 'FavoriteCount']].merge(answer_counts, left_on='Id', right_on='QId', how='left').fillna(0)
qa8['AnswerCategory'] = pd.cut(qa8['AnswerCount'], bins=[-1, 0, qa8['AnswerCount'].quantile(1 / 3),
                                                         qa8['AnswerCount'].quantile(2 / 3),
                                                         qa8['AnswerCount'].max()],
                               labels=['none', 'low', 'medium', 'high'])

result_8 = qa8.groupby('AnswerCategory')['FavoriteCount'].mean()

plt.figure(figsize=(10, 6))
result_8.plot(kind='bar', color=['gray', 'blue', 'orange', 'green'])
plt.xlabel('Answer Category')
plt.ylabel('Average Like Count')
plt.title('Average Like Count by Answer Category')
plt.show()

# Q9:
result_9 = question[['ViewCount', 'Score']].corr()
print("Correlation between view count and like count:", result_9)

plt.figure(figsize=(10, 6))
plt.scatter(question['ViewCount'], question['Score'], alpha=0.5)
plt.xlabel('View Count')
plt.ylabel('Like Count')
plt.title('Correlation between View Count and Like Count')
plt.show()

# Q10:
user['ReputationCategory'] = pd.qcut(user['Reputation'], 3, labels=['low', 'medium', 'high'])
u9 = user[['Id', 'ReputationCategory']].merge(question[['OwnerUserId', 'FavoriteCount']],
                                              left_on='Id', right_on='OwnerUserId', how='inner')

result_10 = u9.groupby(['ReputationCategory'])['FavoriteCount'].sum()

plt.figure(figsize=(10, 6))
result_10.plot(kind='bar', color=['gray', 'blue', 'orange', 'green'])
plt.xlabel('User Category')
plt.ylabel('Average Like Count')
plt.title('Average Like Count for Questions Asked by different Reputation Users')
plt.show()
