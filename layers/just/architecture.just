# docs/architecture.md with its end written anew: what each [= 'project' if 'monorepo' in here else 'file' =] is for, from its first comment, and what uses what
[private]
[script]
architecture:
    export LC_ALL=C # The same order everywhere.
    shopt -s globstar inherit_errexit nullglob
    printf '%s\n\n' "$(sed '/^<!-- generated/,$d' docs/architecture.md)"
    echo '<!-- generated: `just fix` writes all from here on -->'
    printf '\n## [= 'Projects' if 'monorepo' in here else 'Files' =]\n\n| [= 'Project' if 'monorepo' in here else 'File' =] | Responsible for |\n| --- | --- |\n'
    # Of each file, the first line with a letter in it, if that is a comment.
    awk '
        FNR == 1 { found = 0 }
        found || !/[[:alpha:]]/ { next }
        {
            found = 1
            name = FILENAME
[% if 'monorepo' in here %]
            sub("/src/.*", "", name)
[% endif %]
            text = ""
            if (match($0, /^ *("""|\/\*\*|\/\/!|\/\/|\*) */)) text = substr($0, RLENGTH + 1)
            sub(/ *("""|\*\/)$/, "", text)
            gsub(/\|/, "\\|", text)
            print "| `" name "` | " text " |"
        }
[% if 'monorepo' in here %]
    ' py/*/src/*/__init__.py ts/*/src/index.ts rs/*/{,py/,wasm/}src/lib.rs /dev/null
[% else %]
    ' src/**/*.[= 'py' if 'py' in here else 'ts{,x}' if 'ts' in here else 'rs' =] /dev/null
[% endif %]
    uses=$(
[% if 'monorepo' in here %]
[% if 'py' in here %]
        uv workspace metadata --quiet --locked --preview-features workspace-metadata |
            jq -r '.members as $all | .resolution as $its | $all[]? | .path as $from | $its[.id].dependencies[].id as $id | $all[] | select(.id == $id) | "\($from) --> \(.path)"'
[% endif %]
[% if 'ts' in here %]
        jq -rn '[inputs | .path = (input_filename | rtrimstr("/package.json"))] as $all | $all[] as $from | $all[] | select($from.dependencies[.name]) | "\($from.path) --> \(.path)"' ts/*/package.json rs/*/wasm/package.json /dev/null
[% endif %]
[% if 'rs' in here %]
        # Without a crate, cargo fails.
        ! compgen -G "rs/*/Cargo.toml" > /dev/null || cargo metadata --quiet --locked --no-deps --format-version 1 |
            jq -r '.packages[] | (.manifest_path | rtrimstr("/Cargo.toml")) as $from | .dependencies[] | select(.path and .kind == null) | "\($from) --> \(.path)"'
[% endif %]
[% elif 'py' in here %]
        uv run --quiet --locked tach map | jq -r 'to_entries[] | .key as $from | .value[] | "\($from) --> \(.)"'
[% elif 'ts' in here %]
        # bun leaves out an import of types alone.
        bun build src/**/*.ts{,x} --target bun --packages external --outdir dist/map --metafile=dist/map/files.json > /dev/null
        jq -r '.inputs | to_entries[] | .key as $from | .value.imports[] | select(.external | not) | "\($from) --> \(.path)"' dist/map/files.json
[% endif %]
    )
    # Mermaid cannot read a path with brackets in it.
    if [ -n "$uses" ]; then
        printf '\nWhat uses what:\n\n```mermaid\ngraph TD\n%s\n```\n' "$(sed "s|$PWD/||g; s|^|    |" <<< "$uses" | sort --unique)"
    fi
