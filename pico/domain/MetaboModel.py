import pandas as pd
import sklearn
from typing import Union, List
from sklearn.model_selection import RandomizedSearchCV, StratifiedGroupKFold
from ..service import init_logger, log_exceptions

class MetaboModel:
    def __init__(self, model: sklearn, grid_search_configuration: dict, importance_attribute: str):
        self._logger = init_logger()
        self.train = log_exceptions(self._logger)(self.train)  # Apply log_exception decorator
        self.grid_search_param = grid_search_configuration
        self.model = model

        self.importance_attribute = importance_attribute

    def train(
        self,
        folds: int,
        X_train: pd.DataFrame,
        y_train: list,
        cv_algorithms: sklearn.model_selection,
        cv_algorithm_config,
        number_of_processes: int, seed: int,
        folds_groups: Union[List[str],None] = None,
        class_weight: Union[str, None] = None
    ) -> sklearn:

        estimator_params = {"random_state": seed}
        if class_weight is not None and "class_weight" in self.model().get_params():
            estimator_params["class_weight"] = class_weight
        estimator = self.model(**estimator_params)
        
        if folds_groups is not None:
            if cv_algorithms == RandomizedSearchCV:
                search = cv_algorithms(
                    estimator,
                    self.grid_search_param,
                    cv=StratifiedGroupKFold(n_splits=folds, shuffle=True, random_state=seed),
                    random_state=seed,
                    n_jobs=number_of_processes,
                    n_iter=cv_algorithm_config[0]["value"],
                )
            else:
                search = cv_algorithms(
                    estimator,
                    self.grid_search_param,
                    cv=StratifiedGroupKFold(n_splits=folds, shuffle=True, random_state=seed),
                    n_jobs=number_of_processes,
                )

            try:
                search.fit(X_train, y_train, groups=folds_groups)
            except Exception as e:
                message: str = f"{cv_algorithms = } cv{folds:d} folds | X_train size {len(X_train)}) y_train length = {len(y_train)}"
                self._logger.error(message)
                raise
        else:
            if cv_algorithms == RandomizedSearchCV:
                search = cv_algorithms(
                    estimator,
                    self.grid_search_param,
                    cv=folds,
                    random_state=seed,
                    n_jobs=number_of_processes,
                    n_iter=cv_algorithm_config[0]["value"],
                )
            else:
                search = cv_algorithms(
                    estimator,
                    self.grid_search_param,
                    cv=folds,
                    n_jobs=number_of_processes,
                )
        
            try:
                search.fit(X_train, y_train)
            except Exception as e:
                message: str = f"{cv_algorithms = } cv{folds:d} folds | X_train size {len(X_train)}) y_train length = {len(y_train)}"
                self._logger.error(message)
                raise
        
        return search.best_estimator_

    def get_importance_attribute(self):
        return self.importance_attribute

# TODO: dump best model ?
