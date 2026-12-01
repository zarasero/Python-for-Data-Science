def ft_filter(function, iterable):
    """filter(function or None, iterable) --> filter object

Return an iterator yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true."""

    if function is None:
        for item in iterable:
            if item:
                yield item
    else:
        for item in iterable:
            if function(item):
                yield item


def main():
    """Test ft_filter with different conditions."""
    print(list(ft_filter(lambda x: x % 2 == 0, range(10))))
    print(list(ft_filter(lambda x: x > 5, range(10))))
    print(list(ft_filter(None, [0, 1, False, 2, "", 3])))
    a = ft_filter(lambda x: x % 2 == 0, range(10))
    print(a)
    print(next(a))
    print(next(a))
    print(next(a))


if __name__ == "__main__":
    main()
