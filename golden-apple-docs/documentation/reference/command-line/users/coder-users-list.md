# coder users list

Prints the list of users.

Aliases:

* ls

## Usage

```console
coder users list [flags]
```

## Options

### --github-user-id

| Property | Value |
| -------- | ----- |
| Type     | `int` |

Filter users by their GitHub user ID.

### -c, --column

| Property | Value                                                         |
| -------- | ------------------------------------------------------------- |
| Type     | `[id\|username\|name\|email\|created at\|updated at\|status]` |
| Default  | `username,email,created at,status`                            |

Columns to display in table output.

### -o, --output

| Property | Value         |
| -------- | ------------- |
| Type     | `table\|json` |
| Default  | `table`       |

Output format.
