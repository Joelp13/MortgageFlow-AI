function Badge({ text, type = "primary" }) {

    return (

        <span className={`badge badge-${type}`}>

            {text}

        </span>

    );

}

export default Badge;