
from langgraph.graph import StateGraph, START, END

from X_tools import post_tweet

from node import web_scrap,create_tweet,update_tweet

from State import info



graph = StateGraph(info)
graph.add_node("scrap", web_scrap)
graph.add_node("create_tweet",create_tweet)
graph.add_node("tweet_parser",update_tweet)
graph.add_node("post_tweet",post_tweet)

graph.add_edge(START, "scrap")
graph.add_edge("scrap","create_tweet")
graph.add_edge('create_tweet', 'tweet_parser')
graph.add_edge('tweet_parser', 'post_tweet')
graph.add_edge('post_tweet', END)

agentX = graph.compile()

initial_state = {
    "news": [],
    "tweet": "",
    "topic": "sports",
    "url": "https://sports.ndtv.com/"
    
}
result = agentX.invoke(initial_state)
print(result["tweet"])
