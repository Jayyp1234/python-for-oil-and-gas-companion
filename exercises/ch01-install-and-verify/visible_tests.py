expect_true(
    isinstance(np_version, str) and len(np_version) > 0,
    name="np_version is a non-empty string",
)
expect_true(
    isinstance(pd_version, str) and len(pd_version) > 0,
    name="pd_version is a non-empty string",
)
expect_true(
    isinstance(mpl_version, str) and len(mpl_version) > 0,
    name="mpl_version is a non-empty string",
)
