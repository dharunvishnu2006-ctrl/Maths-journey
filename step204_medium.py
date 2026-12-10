
import numpy as np
from scipy.stats import spearmanr, pearsonr

x = np.arange(1, 9)

clean = np.array([40, 45, 52, 58, 63, 70, 76, 82])
typo = np.array([40, 45, 52, 580, 63, 70, 76, 82])

print("CLEAN DATA")
print("Pearson:", round(pearsonr(x, clean)[0], 4))
print("Spearman:", round(spearmanr(x, clean).statistic, 4))

print("\nTYPO DATA")
print("Pearson:", round(pearsonr(x, typo)[0], 4))
print("Spearman:", round(spearmanr(x, typo).statistic, 4))
