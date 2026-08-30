document.addEventListener("DOMContentLoaded", () => {

    const counters =
        document.querySelectorAll(".stat-number");


    const observer =
        new IntersectionObserver(
            (entries, observer) => {

                entries.forEach((entry) => {

                    if (!entry.isIntersecting) {
                        return;
                    }


                    const counter =
                        entry.target;

                    const target =
                        Number(
                            counter.dataset.target
                        );

                    const suffix =
                        counter.dataset.suffix || "";


                    let startTime = null;

                    const duration = 1800;


                    function animate(time) {

                        if (!startTime) {
                            startTime = time;
                        }


                        const progress =
                            Math.min(
                                (time - startTime) /
                                duration,
                                1
                            );


                        const eased =
                            1 -
                            Math.pow(
                                1 - progress,
                                3
                            );


                        const value =
                            Math.floor(
                                target * eased
                            );


                        counter.textContent =
                            value.toLocaleString("en-US") +
                            suffix;


                        if (progress < 1) {

                            requestAnimationFrame(
                                animate
                            );

                        } else {

                            counter.textContent =
                                target.toLocaleString(
                                    "en-US"
                                ) +
                                suffix;

                        }

                    }


                    requestAnimationFrame(
                        animate
                    );


                    observer.unobserve(counter);

                });

            },
            {
                threshold: 0.4
            }
        );


    counters.forEach((counter) => {

        observer.observe(counter);

    });

});