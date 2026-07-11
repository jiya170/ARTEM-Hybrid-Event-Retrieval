import numpy as np
import pickle
class FusionART:
    def __init__(self, numspace, lengths, beta, alpha, gamma, rho):
        self.numspace = numspace
        self.lengths = lengths

        self.beta = beta
        self.alpha = alpha
        self.gamma = gamma
        self.rho = rho

        self.codes = []

        self.activityF1 = None
    def setActivityF1(self, vector):
        self.activityF1 = vector  
    def uncommitted(self, index):
        return index >= len(self.codes)
    def matchValField(self, query, weight):
        query = np.array(query, dtype=float)
        weight = np.array(weight, dtype=float)

        numerator = np.minimum(query, weight).sum()
        denominator = query.sum()

        if denominator == 0:
            return 0.0

        return float(numerator / denominator)
    def resSearch(self):

    # First event -> create first node
        if len(self.codes) == 0:
            return 0

        best_index = -1
        best_score = -1

        for i, code in enumerate(self.codes):

            matches = []

            for k in range(self.numspace):
                score = self.matchValField(
                    self.activityF1[k],
                    code["weights"][k]
                )
                matches.append(score)

            avg_score = np.mean(matches)

        # Check vigilance
            passed = True
            for k in range(self.numspace):
                if matches[k] < self.rho[k]:
                    passed = False
                    break

            if passed and avg_score > best_score:
                best_score = avg_score
                best_index = i

    # If no existing node satisfies vigilance,
    # create a new node.
        if best_index == -1:
            return len(self.codes)

        return best_index
    
    def autoLearn(self, index):
        """
        Store a new event or update an existing one.
        """

        if index >= len(self.codes):
            self.codes.append({
                "weights": [list(x) if isinstance(x, list) else x for x in self.activityF1]
            })
        else:
            self.codes[index]["weights"] = [
                list(x) if isinstance(x, list) else x
                for x in self.activityF1
            ]

def saveFusionARTNetwork(fa, path):
    """
    Save FusionART network to a file.
    """
    with open(path, "wb") as f:
        pickle.dump(fa, f)  

def loadFusionARTNetwork(fa, path):
    """
    Load FusionART network from a file.
    """
    with open(path, "rb") as f:
        loaded = pickle.load(f)

    fa.codes = loaded.codes             