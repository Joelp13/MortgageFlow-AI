import { useEffect, useMemo, useState } from "react";

import PageHeader from "../components/ui/PageHeader";

import ExceptionToolbar from "../components/ExceptionToolbar";
import ExceptionCard from "../components/ExceptionCard";

import {

    getUnresolvedExceptions,

} from "../api/exceptionService";

function Exceptions() {

    const [

        exceptions,

        setExceptions,

    ] = useState([]);

    const [

        search,

        setSearch,

    ] = useState("");

    useEffect(() => {

        loadExceptions();

    }, []);

    async function loadExceptions() {

        try {

            const data =

                await getUnresolvedExceptions();

            setExceptions(data);

        }

        catch (error) {

            console.error(error);

        }

    }

    const filtered = useMemo(() => {

        return exceptions.filter(exception =>

            exception.record_id

                ?.toLowerCase()

                .includes(

                    search.toLowerCase()

                )

        );

    }, [

        exceptions,

        search,

    ]);

    return (

        <div className="page">

            <PageHeader

                title="Exception Queue"

                subtitle="Applications requiring manual review."

            />

            <ExceptionToolbar

                search={search}

                setSearch={setSearch}

            />

            {

                filtered.length === 0 ?

                (

                    <p>

                        No unresolved exceptions.

                    </p>

                )

                :

                (

                    filtered.map(exception => (

                        <ExceptionCard

                            key={exception.id}

                            exception={exception}

                        />

                    ))

                )

            }

        </div>

    );

}

export default Exceptions;