def peek(self) -> Union[int, None]:
    if self.__source is not None:
        return self.__source
    try:
        return next(self.to_edge_list())[0]
    except StopIteration:
        return None