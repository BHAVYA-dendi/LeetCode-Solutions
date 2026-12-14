from collections import defaultdict, deque
import heapq
from typing import List


class Twitter:

  def __init__(self):
    self.time = 0
    self.tweets = defaultdict(lambda: deque(maxlen=10))
    self.following = defaultdict(set)

  def postTweet(self, userId: int, tweetId: int) -> None:
    self.time -= 1
    self.tweets[userId].appendleft((self.time, tweetId))

  def getNewsFeed(self, userId: int) -> List[int]:
    users = self.following[userId] | {userId}
    merged = heapq.merge(*(self.tweets[u] for u in users))
    return [tweet_id for _, tweet_id in heapq.nsmallest(10, merged)]

  def follow(self, followerId: int, followeeId: int) -> None:
    if followerId != followeeId:
      self.following[followerId].add(followeeId)

  def unfollow(self, followerId: int, followeeId: int) -> None:
    self.following[followerId].discard(followeeId)

