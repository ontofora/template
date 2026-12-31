# Each Dockerfile's image, started until its HEALTHCHECK passes, then tagged `<project>:dev` after its label
[private]
[script]
build-docker *projects:
    git ls-files -- "$@" | { grep 'Dockerfile$' || true; } | while read -r file; do
        (
            exec 9< /tmp && flock 9 # One build at a time on this machine: they share the tag, and each would prune what another just built.
            image=$(docker build --quiet --file "$file" .) || { docker build --file "$file" .; exit 1; } # Again, to show why.
            name=$(docker inspect --format '{{{{ .Config.Labels.project }}' "$image")
            container=$(docker run --detach "$image")
            trap 'docker rm --force "$container" > /dev/null' EXIT
            while health=$(docker inspect --format '{{{{ .State.Health.Status }}' "$container"); [ "$health" = starting ]; do sleep 1; done
            [ "$health" = healthy ] || { docker logs "$container"; exit 1; }
            docker tag "$image" "$name:dev" # Not before: a second checkout's build would take the tag, and the image with it.
            docker image prune --force --filter "label=project=$name" > /dev/null || true # The one that had the tag, unless another build is pruning too.
            echo "$name:dev is $image"
        )
    done
