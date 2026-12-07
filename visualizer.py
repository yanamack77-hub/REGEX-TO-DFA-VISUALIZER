import networkx as nx


def draw_automaton(machine, ax, title, active_state=None):
    ax.clear()

    graph = nx.DiGraph()
    graph.add_nodes_from(sorted(machine.states))

    edge_labels = {}

    for (start, symbol), destinations in machine.transitions.items():

        # NFA transitions can have multiple destinations.
        if isinstance(destinations, (set, frozenset)):
            targets = destinations
        else:
            targets = [destinations]

        for end in targets:
            graph.add_edge(start, end)

            edge = (start, end)

            if edge not in edge_labels:
                edge_labels[edge] = []

            edge_labels[edge].append(symbol)

    labels = {
        edge: ", ".join(sorted(symbols))
        for edge, symbols in edge_labels.items()
    }

    positions = nx.spring_layout(graph, seed=42, k=2)

    colors = []

    for state in graph.nodes:
        if state == active_state:
            colors.append("orange")
        elif state in machine.accept_states:
            colors.append("lightgreen")
        elif state == machine.start_state:
            colors.append("lightblue")
        else:
            colors.append("lightgray")

    nx.draw_networkx_nodes(
        graph,
        positions,
        node_color=colors,
        node_size=850,
        edgecolors="black",
        ax=ax
    )

    nx.draw_networkx_labels(
        graph,
        positions,
        font_size=10,
        ax=ax
    )

    nx.draw_networkx_edges(
        graph,
        positions,
        arrows=True,
        arrowsize=18,
        node_size=850,
        connectionstyle="arc3,rad=0.12",
        ax=ax
    )

    nx.draw_networkx_edge_labels(
        graph,
        positions,
        edge_labels=labels,
        font_size=9,
        connectionstyle="arc3,rad=0.12",
        ax=ax
    )

    # Draw a second circle around accepting states.
    accepting = list(machine.accept_states)

    if accepting:
        nx.draw_networkx_nodes(
            graph,
            positions,
            nodelist=accepting,
            node_size=1100,
            node_color="none",
            edgecolors="black",
            ax=ax
        )

    # Draw an arrow pointing to the starting state.
    x, y = positions[machine.start_state]

    ax.annotate(
        "",
        xy=(x, y),
        xytext=(x - 0.35, y + 0.15),
        arrowprops={
            "arrowstyle": "->",
            "color": "blue",
            "shrinkB": 17
        }
    )

    ax.set_title(title)
    ax.margins(0.25)
    ax.axis("off")