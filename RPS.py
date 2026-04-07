def player(prev_play, history=[], transition_matrix={}):
    # On réinitialise tout au début d'un nouveau match
    if not prev_play:
        history.clear()
        transition_matrix.clear()
        return "R" # On commence avec la Pierre par défaut

    # On enregistre le coup que l'adversaire vient de jouer
    history.append(prev_play)
    
    # On utilise une chaîne de Markov d'ordre 4.
    # C'est le compromis idéal pour battre les 4 bots, surtout Abbey.
    n = 4
    
    # On remplit notre "matrice" de transition au fur et à mesure
    if len(history) > n:
        # On regarde la séquence de coups juste avant celui-là
        sequence = "".join(history[-(n+1):-1])
        if sequence not in transition_matrix:
            transition_matrix[sequence] = {"R": 0, "P": 0, "S": 0}
        
        # On note que ce coup (prev_play) est apparu après cette séquence
        transition_matrix[sequence][prev_play] += 1

    # Maintenant, on essaie de deviner ce que l'adversaire va jouer ensuite
    # en regardant les n derniers coups qu'il a faits.
    current_pattern = "".join(history[-n:])
    
    if current_pattern in transition_matrix:
        # On prend le coup le plus fréquent après cette séquence
        statistiques = transition_matrix[current_pattern]
        prediction = max(statistiques, key=statistiques.get)
    else:
        # Si on ne connaît pas encore cette séquence, on joue Pierre par défaut
        prediction = "R"

    # La réponse idéale : on joue ce qui bat leur coup prévu
    contres = {'P': 'S', 'R': 'P', 'S': 'R'}
    
    return contres[prediction]
