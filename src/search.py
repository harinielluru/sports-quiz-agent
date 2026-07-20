from ddgs import DDGS


def web_search(query, max_results=5):
    """
    Search the web using DDGS (DuckDuckGo Search)
    """

    results = []

    with DDGS() as ddgs:
        search_results = ddgs.text(query, max_results=max_results)

        for result in search_results:
            title = result.get("title", "")
            body = result.get("body", "")
            results.append(f"{title}\n{body}")

    return "\n\n".join(results)


if __name__ == "__main__":
    print(web_search("Latest Cricket World Cup"))