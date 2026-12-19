import numpy as np
import pandas as pd

from uslup.evaluate import feature_model
from uslup.export import model_dict, predict_proba


def test_json_modeli_sklearn_olasiligini_verir():
    rng = np.random.default_rng(3)
    x = pd.DataFrame(rng.normal(size=(60, 4)), columns=list("abcd"))
    y = np.repeat(["T", "S", "E"], 20)
    x["a"] += np.select([y == "T", y == "S"], [-2.0, 0.0], 2.0)
    gs = feature_model(0).fit(x, y, groups=np.arange(60) % 6)
    m = model_dict(gs, list(x.columns), 60, 6)
    assert m["sınıflar"] == sorted(set(y))
    assert np.allclose(predict_proba(m, x.to_numpy()), gs.predict_proba(x), rtol=0, atol=1e-12)
