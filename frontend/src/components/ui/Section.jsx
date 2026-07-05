import Card from "./Card";

function Section({

    title,

    children,

}) {

    return (

        <Card>

            <h2 className="section-title">

                {title}

            </h2>

            {children}

        </Card>

    );

}

export default Section;