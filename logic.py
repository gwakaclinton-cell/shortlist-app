def decide(accredited, case, fourgl):
    if accredited:
        if case:
            return "Interview on 20th June"
        return "Interview on 2nd July"
    if case:
        return "Placed on waiting list"
    if fourgl:
        return "Application photocopied and sent to public authority"
    return "Rejected"